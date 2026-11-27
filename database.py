"""
CarBot Database Management Module
Handles SQLite persistence for Users, Garage Vehicles, and Orders.
Owner: Arshid Ahmad Malik
"""

import sqlite3
import os
import json
import logging
import threading
from contextlib import contextmanager
from werkzeug.security import generate_password_hash, check_password_hash
from typing import Optional, Dict, List, Any
import re

logger = logging.getLogger("CarBot.Database")

# Global connection pool for PostgreSQL (Neon, Supabase, RDS)
_pg_pool = None
_pg_pool_lock = threading.Lock()


def is_serverless_environment() -> bool:
    """Detect whether execution is occurring in a serverless environment (Vercel, AWS Lambda)."""
    return bool(
        os.environ.get('VERCEL') == '1'
        or os.environ.get('VERCEL') == 'true'
        or os.environ.get('AWS_LAMBDA_FUNCTION_NAME')
        or os.environ.get('VERCEL_ENV')
    )


def get_database_backend() -> str:
    """
    Determine the active database engine based on DATABASE_URL.
    Returns 'postgres' when configured with postgresql:// or postgres:// URI,
    otherwise defaults to 'sqlite'.
    """
    db_url = (os.environ.get('DATABASE_URL') or '').strip()
    if db_url.startswith('postgres://') or db_url.startswith('postgresql://'):
        return 'postgres'
    return 'sqlite'


def get_db_path() -> str:
    """
    Resolve database path or connection URL with precedence:
    1. DATABASE_URL environment variable (PostgreSQL connection string or sqlite:///path)
    2. DATABASE_PATH environment variable (filesystem path)
    3. Ephemeral /tmp/carbot.db fallback when running on Vercel / AWS Lambda
    4. Default local SQLite file carbot.db in application root directory
    """
    db_url = os.environ.get('DATABASE_URL')
    if db_url:
        if db_url.startswith('sqlite:///'):
            return db_url.replace('sqlite:///', '')
        if db_url.startswith('sqlite://'):
            return db_url.replace('sqlite://', '')
        if db_url.startswith('postgres://') or db_url.startswith('postgresql://'):
            return db_url
        if '://' in db_url:
            scheme = db_url.split('://')[0]
            logger.warning(
                "DATABASE_URL specifies scheme '%s://', which is not recognized. "
                "Supported schemes are postgresql://, postgres://, and sqlite:///.",
                scheme
            )
        else:
            return db_url

    db_path = os.environ.get('DATABASE_PATH')
    if db_path:
        return db_path

    if is_serverless_environment():
        return '/tmp/carbot.db'

    return os.path.join(os.path.dirname(__file__), 'carbot.db')


DB_PATH = get_db_path()


class DictRow(dict):
    """
    Row object compatible with sqlite3.Row:
    Supports key access row['col'], positional index access row[0],
    dictionary conversion dict(row), iteration, and len().
    """
    def __init__(self, keys, values):
        super().__init__(zip(keys, values))
        self._values = tuple(values)
        self._keys = tuple(keys)

    def __getitem__(self, item):
        if isinstance(item, int):
            return self._values[item]
        return super().__getitem__(item)

    def keys(self):
        return self._keys


def _translate_sql_placeholders(sql: str) -> str:
    """Safely replace '?' parameter placeholders with '%s' outside single-quoted string literals."""
    tokens = []
    in_quote = False
    escape = False
    for ch in sql:
        if ch == "'" and not escape:
            in_quote = not in_quote
            tokens.append(ch)
        elif ch == '?' and not in_quote:
            tokens.append('%s')
        else:
            tokens.append(ch)
        if ch == '\\' and in_quote:
            escape = not escape
        else:
            escape = False
    return "".join(tokens)


def _should_append_returning_id(sql_stripped: str) -> bool:
    """Determine whether an INSERT query targets an auto-incrementing table and needs RETURNING id."""
    upper_sql = sql_stripped.strip().upper()
    if not upper_sql.startswith("INSERT INTO"):
        return False
    if "RETURNING" in upper_sql:
        return False
    auto_id_tables = {
        'users', 'cars', 'orders', 'service_requests',
        'service_history', 'contact_inquiries', 'user_activity'
    }
    parts = sql_stripped.strip().split()
    if len(parts) >= 3:
        table_candidate = parts[2].strip('("`\'').lower()
        return table_candidate in auto_id_tables
    return False


class PostgresCursorWrapper:
    """
    Wraps a psycopg2 cursor to provide a sqlite3-compatible interface:
    translates '?' to '%s', emulates cursor.lastrowid via RETURNING id,
    and returns DictRow objects supporting both key and index access.
    """
    def __init__(self, raw_cursor):
        self._cursor = raw_cursor
        self.lastrowid = None

    def execute(self, sql: str, params=None):
        sql_translated = _translate_sql_placeholders(sql)
        needs_returning = _should_append_returning_id(sql)
        if needs_returning:
            sql_translated = sql_translated.rstrip('; \t\n') + " RETURNING id;"

        if params is not None:
            self._cursor.execute(sql_translated, params)
        else:
            self._cursor.execute(sql_translated)

        if needs_returning:
            try:
                ret_row = self._cursor.fetchone()
                if ret_row:
                    self.lastrowid = ret_row[0]
            except Exception:
                self.lastrowid = None
        else:
            self.lastrowid = None
        return self

    def executemany(self, sql: str, seq_of_params):
        sql_translated = _translate_sql_placeholders(sql)
        self._cursor.executemany(sql_translated, seq_of_params)
        self.lastrowid = None
        return self

    def fetchone(self):
        row = self._cursor.fetchone()
        if row is None:
            return None
        col_names = [desc[0] for desc in self._cursor.description]
        return DictRow(col_names, row)

    def fetchall(self):
        rows = self._cursor.fetchall()
        if not rows:
            return []
        col_names = [desc[0] for desc in self._cursor.description]
        return [DictRow(col_names, r) for r in rows]

    def fetchmany(self, size=None):
        rows = self._cursor.fetchmany(size) if size else self._cursor.fetchmany()
        if not rows:
            return []
        col_names = [desc[0] for desc in self._cursor.description]
        return [DictRow(col_names, r) for r in rows]

    @property
    def rowcount(self):
        return self._cursor.rowcount

    @property
    def description(self):
        return self._cursor.description

    def close(self):
        self._cursor.close()


class PostgresConnectionWrapper:
    """
    Wraps a psycopg2 connection borrowed from a pool to provide
    context manager cleanup and commit/rollback capabilities.
    """
    def __init__(self, raw_conn, pool):
        self._conn = raw_conn
        self._pool = pool
        self._closed = False
        self._broken = False

    def cursor(self):
        return PostgresCursorWrapper(self._conn.cursor())

    def commit(self):
        self._conn.commit()

    def rollback(self):
        try:
            self._conn.rollback()
        except Exception:
            self._broken = True

    def mark_broken(self):
        self._broken = True

    def close(self):
        if not self._closed:
            self._closed = True
            raw_closed = getattr(self._conn, 'closed', 0)
            is_dead = self._broken or (isinstance(raw_closed, int) and raw_closed != 0)
            if self._pool and not getattr(self._pool, 'closed', False):
                if is_dead:
                    self._pool.putconn(self._conn, close=True)
                else:
                    self._pool.putconn(self._conn)
            else:
                try:
                    self._conn.close()
                except Exception:
                    pass


def get_pg_connection_pool(database_url: str):
    """
    Manage a thread-safe connection pool for PostgreSQL connections.
    Normalizes 'postgres://' URLs to 'postgresql://' for psycopg2 compliance.
    """
    global _pg_pool
    if _pg_pool is None or getattr(_pg_pool, 'closed', False):
        with _pg_pool_lock:
            if _pg_pool is None or getattr(_pg_pool, 'closed', False):
                normalized_url = database_url
                if normalized_url.startswith('postgres://'):
                    normalized_url = 'postgresql://' + normalized_url[len('postgres://'):]
                import psycopg2.pool
                _pg_pool = psycopg2.pool.ThreadedConnectionPool(1, 10, dsn=normalized_url)
                logger.info("Initialized PostgreSQL threaded connection pool.")
    return _pg_pool


def close_pg_connection_pool():
    """Close all open connections in the PostgreSQL connection pool."""
    global _pg_pool
    with _pg_pool_lock:
        if _pg_pool and not getattr(_pg_pool, 'closed', False):
            _pg_pool.closeall()
            _pg_pool = None
            logger.info("Closed PostgreSQL connection pool.")


@contextmanager
def get_db():
    """
    Get a database connection with dictionary-like row access, safely closed after context exits.
    Automatically routes to PostgreSQL connection pool or SQLite connection based on configuration.
    Includes connection liveness verification for resilient serverless resumption.
    """
    backend = get_database_backend()
    if backend == 'postgres':
        db_url = get_db_path()
        pool = get_pg_connection_pool(db_url)
        conn = None
        for _ in range(3):
            candidate = pool.getconn()
            if getattr(candidate, 'closed', 0) != 0:
                try:
                    pool.putconn(candidate, close=True)
                except Exception:
                    pass
                continue
            try:
                with candidate.cursor() as test_cur:
                    test_cur.execute("SELECT 1;")
                conn = candidate
                break
            except Exception:
                try:
                    pool.putconn(candidate, close=True)
                except Exception:
                    pass

        if conn is None:
            conn = pool.getconn()

        wrapped_conn = PostgresConnectionWrapper(conn, pool)
        try:
            yield wrapped_conn
        except Exception:
            wrapped_conn.mark_broken()
            try:
                wrapped_conn.rollback()
            except Exception:
                pass
            raise
        finally:
            wrapped_conn.close()
    else:
        conn = sqlite3.connect(get_db_path())
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON;")
        try:
            yield conn
        except Exception:
            try:
                conn.rollback()
            except Exception:
                pass
            raise
        finally:
            conn.close()


PG_SCHEMA_STATEMENTS = [
    """
    CREATE TABLE IF NOT EXISTS users (
        id SERIAL PRIMARY KEY,
        username VARCHAR(255) UNIQUE NOT NULL,
        email VARCHAR(255) UNIQUE NOT NULL,
        password_hash TEXT NOT NULL,
        full_name VARCHAR(255) NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS cars (
        id SERIAL PRIMARY KEY,
        user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
        make VARCHAR(100) NOT NULL,
        model VARCHAR(100) NOT NULL,
        year INTEGER NOT NULL,
        mileage INTEGER NOT NULL DEFAULT 50000,
        engine VARCHAR(100) DEFAULT 'Petrol',
        color VARCHAR(50) DEFAULT 'Silver',
        license_plate VARCHAR(50) DEFAULT '',
        notes TEXT DEFAULT '',
        status VARCHAR(50) DEFAULT 'Good',
        rpm INTEGER DEFAULT 2500,
        temperature INTEGER DEFAULT 85,
        oil_level INTEGER DEFAULT 90,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS orders (
        id SERIAL PRIMARY KEY,
        user_id INTEGER REFERENCES users(id) ON DELETE SET NULL,
        order_number VARCHAR(100) UNIQUE NOT NULL,
        total_amount DOUBLE PRECISION NOT NULL,
        items_json TEXT NOT NULL,
        status VARCHAR(50) DEFAULT 'Confirmed',
        shipping_name VARCHAR(255),
        shipping_address TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS parts (
        id VARCHAR(100) PRIMARY KEY,
        name VARCHAR(255) NOT NULL,
        category VARCHAR(100) NOT NULL,
        oem_number VARCHAR(100),
        brand VARCHAR(100) NOT NULL,
        condition_type VARCHAR(100) DEFAULT 'New OEM',
        description TEXT,
        base_price DOUBLE PRECISION NOT NULL,
        price_inr DOUBLE PRECISION NOT NULL,
        image_url TEXT,
        warranty VARCHAR(100),
        specs_json TEXT,
        compatibility_json TEXT,
        in_stock INTEGER DEFAULT 1,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS part_offers (
        id SERIAL PRIMARY KEY,
        part_id VARCHAR(100) NOT NULL REFERENCES parts(id) ON DELETE CASCADE,
        seller_name VARCHAR(255) NOT NULL,
        seller_location VARCHAR(255) NOT NULL,
        seller_rating DOUBLE PRECISION DEFAULT 4.5,
        seller_reviews INTEGER DEFAULT 50,
        condition VARCHAR(100) NOT NULL,
        price DOUBLE PRECISION NOT NULL,
        price_inr DOUBLE PRECISION NOT NULL,
        delivery_charge DOUBLE PRECISION DEFAULT 0.0,
        delivery_days INTEGER DEFAULT 2,
        stock_status VARCHAR(50) DEFAULT 'In Stock',
        warranty VARCHAR(100),
        return_policy VARCHAR(255),
        source_type VARCHAR(100) DEFAULT 'Verified Distributor',
        source_url TEXT,
        last_verified TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (part_id) REFERENCES parts(id) ON DELETE CASCADE
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS service_providers (
        id VARCHAR(100) PRIMARY KEY,
        name VARCHAR(255) NOT NULL,
        category VARCHAR(100) NOT NULL,
        provider_type VARCHAR(100) NOT NULL,
        address TEXT NOT NULL,
        city VARCHAR(100) NOT NULL,
        pin_code VARCHAR(50),
        lat DOUBLE PRECISION NOT NULL,
        lng DOUBLE PRECISION NOT NULL,
        phone VARCHAR(50),
        website TEXT,
        rating DOUBLE PRECISION DEFAULT 4.8,
        reviews_count INTEGER DEFAULT 100,
        rating_source VARCHAR(100),
        hours VARCHAR(100),
        specialties_json TEXT,
        services_offered_json TEXT,
        verified INTEGER DEFAULT 1,
        last_checked TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS service_requests (
        id SERIAL PRIMARY KEY,
        request_number VARCHAR(100) UNIQUE NOT NULL,
        user_id INTEGER REFERENCES users(id) ON DELETE SET NULL,
        provider_id VARCHAR(100) NOT NULL,
        provider_name VARCHAR(255) NOT NULL,
        vehicle_info TEXT NOT NULL,
        service_category VARCHAR(100) NOT NULL,
        problem_description TEXT NOT NULL,
        preferred_date VARCHAR(50),
        contact_name VARCHAR(255) NOT NULL,
        contact_phone VARCHAR(50) NOT NULL,
        contact_email VARCHAR(255) NOT NULL,
        status VARCHAR(50) DEFAULT 'Pending',
        estimated_cost DOUBLE PRECISION,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS service_history (
        id SERIAL PRIMARY KEY,
        user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
        car_id INTEGER NOT NULL REFERENCES cars(id) ON DELETE CASCADE,
        service_date VARCHAR(50) NOT NULL,
        service_type VARCHAR(100) NOT NULL,
        mileage INTEGER NOT NULL,
        cost DOUBLE PRECISION NOT NULL,
        workshop_name VARCHAR(255) NOT NULL,
        notes TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS contact_inquiries (
        id SERIAL PRIMARY KEY,
        name VARCHAR(255) NOT NULL,
        email VARCHAR(255) NOT NULL,
        mobile VARCHAR(50) NOT NULL,
        subject VARCHAR(255) NOT NULL,
        reason VARCHAR(100) NOT NULL,
        message TEXT NOT NULL,
        ip_address VARCHAR(50),
        user_agent TEXT,
        email_sent INTEGER DEFAULT 0,
        status VARCHAR(50) DEFAULT 'New',
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS user_activity (
        id SERIAL PRIMARY KEY,
        user_id INTEGER REFERENCES users(id) ON DELETE SET NULL,
        action VARCHAR(100) NOT NULL,
        details_json TEXT,
        ip_address VARCHAR(50),
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS app_settings (
        key VARCHAR(100) PRIMARY KEY,
        value TEXT NOT NULL,
        description TEXT,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """
]


def _init_sqlite_schema(cursor):
    """Create all SQLite tables and foreign key constraints."""
    # 1. Users table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            full_name TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
    """)

    # 2. Vehicles / Cars table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS cars (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            make TEXT NOT NULL,
            model TEXT NOT NULL,
            year INTEGER NOT NULL,
            mileage INTEGER NOT NULL DEFAULT 50000,
            engine TEXT DEFAULT 'Petrol',
            color TEXT DEFAULT 'Silver',
            license_plate TEXT DEFAULT '',
            notes TEXT DEFAULT '',
            status TEXT DEFAULT 'Good',
            rpm INTEGER DEFAULT 2500,
            temperature INTEGER DEFAULT 85,
            oil_level INTEGER DEFAULT 90,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        );
    """)

    # 3. Orders table (for parts shop)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            order_number TEXT UNIQUE NOT NULL,
            total_amount REAL NOT NULL,
            items_json TEXT NOT NULL,
            status TEXT DEFAULT 'Confirmed',
            shipping_name TEXT,
            shipping_address TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL
        );
    """)

    # 4. Spare Parts Catalogue Table (15 Automotive Categories)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS parts (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            oem_number TEXT,
            brand TEXT NOT NULL,
            condition_type TEXT DEFAULT 'New OEM',
            description TEXT,
            base_price REAL NOT NULL,
            price_inr REAL NOT NULL,
            image_url TEXT,
            warranty TEXT,
            specs_json TEXT,
            compatibility_json TEXT NOT NULL,
            in_stock INTEGER DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
    """)

    # 5. Multi-Seller Part Offers Table (for "Find the Best Price" Comparison)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS part_offers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            part_id TEXT NOT NULL,
            seller_name TEXT NOT NULL,
            seller_location TEXT NOT NULL,
            seller_rating REAL DEFAULT 4.5,
            seller_reviews INTEGER DEFAULT 50,
            condition TEXT NOT NULL,
            price REAL NOT NULL,
            price_inr REAL NOT NULL,
            delivery_charge REAL DEFAULT 0.0,
            delivery_days INTEGER DEFAULT 2,
            stock_status TEXT DEFAULT 'In Stock',
            warranty TEXT,
            return_policy TEXT,
            source_type TEXT DEFAULT 'Verified Distributor',
            source_url TEXT,
            last_verified TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (part_id) REFERENCES parts(id) ON DELETE CASCADE
        );
    """)

    # 6. Service Providers / Workshops Directory Table (19 Provider Categories)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS service_providers (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            provider_type TEXT NOT NULL,
            address TEXT NOT NULL,
            city TEXT NOT NULL,
            pin_code TEXT,
            lat REAL NOT NULL,
            lng REAL NOT NULL,
            phone TEXT,
            website TEXT,
            rating REAL DEFAULT 4.8,
            reviews_count INTEGER DEFAULT 100,
            rating_source TEXT,
            hours TEXT,
            specialties_json TEXT,
            services_offered_json TEXT,
            verified INTEGER DEFAULT 1,
            last_checked TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
    """)

    # 7. Service & Quote Requests Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS service_requests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            request_number TEXT UNIQUE NOT NULL,
            user_id INTEGER,
            provider_id TEXT NOT NULL,
            provider_name TEXT NOT NULL,
            vehicle_info TEXT NOT NULL,
            service_category TEXT NOT NULL,
            problem_description TEXT NOT NULL,
            preferred_date TEXT,
            contact_name TEXT NOT NULL,
            contact_phone TEXT NOT NULL,
            contact_email TEXT NOT NULL,
            status TEXT DEFAULT 'Pending',
            estimated_cost REAL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL
        );
    """)

    # 8. Digital Vehicle Service History Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS service_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            car_id INTEGER NOT NULL,
            service_date TEXT NOT NULL,
            service_type TEXT NOT NULL,
            mileage INTEGER NOT NULL,
            cost REAL NOT NULL,
            workshop_name TEXT NOT NULL,
            notes TEXT DEFAULT '',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
            FOREIGN KEY (car_id) REFERENCES cars(id) ON DELETE CASCADE
        );
    """)

    # 9. Contact Inquiries Table (Owner Inbound Messages)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS contact_inquiries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            mobile TEXT NOT NULL,
            subject TEXT NOT NULL,
            reason TEXT NOT NULL,
            message TEXT NOT NULL,
            ip_address TEXT,
            user_agent TEXT,
            email_sent INTEGER DEFAULT 0,
            status TEXT DEFAULT 'New',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
    """)

    # 10. User Activity Audit Log
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS user_activity (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            action TEXT NOT NULL,
            details_json TEXT,
            ip_address TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE SET NULL
        );
    """)

    # 11. Application Settings & Runtime Configuration
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS app_settings (
            key TEXT PRIMARY KEY,
            value TEXT NOT NULL,
            description TEXT,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
    """)


def init_db():
    """Initialize database tables and seed demo vehicles."""
    backend = get_database_backend()
    if backend == 'sqlite':
        target_path = get_db_path()
        db_dir = os.path.dirname(target_path)
        if db_dir and not os.path.exists(db_dir):
            try:
                os.makedirs(db_dir, exist_ok=True)
            except OSError as e:
                logger.error("Failed to create database directory '%s': %s", db_dir, e)
                raise

        if is_serverless_environment() and not (os.environ.get('DATABASE_URL') or os.environ.get('DATABASE_PATH')):
            logger.info(
                "Serverless environment detected (Vercel/AWS Lambda). "
                "Using ephemeral fallback SQLite database at: %s. "
                "Note: /tmp storage is ephemeral across serverless cold starts. "
                "Configure DATABASE_URL with a PostgreSQL instance for durable production persistence.",
                target_path
            )
        else:
            logger.info("Initializing SQLite database at: %s", target_path)
    else:
        logger.info("Initializing PostgreSQL database engine with connection pooling.")

    with get_db() as conn:
        cursor = conn.cursor()

        if backend == 'postgres':
            logger.info("Ensuring PostgreSQL schema tables exist...")
            for stmt in PG_SCHEMA_STATEMENTS:
                cursor.execute(stmt)
            conn.commit()
        else:
            _init_sqlite_schema(cursor)
            conn.commit()

        # Seed default demo user if not present
        cursor.execute("SELECT id FROM users WHERE email = 'arshid@carbot.ai'")
        user = cursor.fetchone()
        if not user:
            default_pw_hash = generate_password_hash("CarBot2025!")
            cursor.execute("""
                INSERT INTO users (username, email, password_hash, full_name)
                VALUES ('arshid', 'arshid@carbot.ai', ?, 'Arshid Ahmad Malik')
            """, (default_pw_hash,))
            user_id = cursor.lastrowid
        else:
            user_id = user['id']

        # Seed initial vehicles if table is empty
        cursor.execute("SELECT COUNT(*) as count FROM cars")
        row = cursor.fetchone()
        if row['count'] == 0:
            sample_cars = [
                (user_id, 'Toyota', 'Supra MK5', 2023, 24000, 'Petrol Turbo', 'Electric Cyan', 'CAR-001', 'Scheduled oil change and telemetry check complete.', 'Good', 2400, 88, 92),
                (user_id, 'Porsche', 'Taycan 4S', 2024, 15000, 'Electric', 'Graphite Matte', 'EV-770', 'Battery health 99%, regenerative brake pads checked.', 'Good', 1800, 72, 98),
                (user_id, 'BMW', 'M4 Competition', 2022, 68000, 'Petrol Twin-Turbo', 'Shadow Black', 'M4-992', 'Slight coolant temperature fluctuation noted under heavy load.', 'Warning', 3200, 102, 68)
            ]
            cursor.executemany("""
                INSERT INTO cars (user_id, make, model, year, mileage, engine, color, license_plate, notes, status, rpm, temperature, oil_level)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, sample_cars)
            conn.commit()

        # Seed parts catalogue and multi-seller offers if empty
        cursor.execute("SELECT COUNT(*) as count FROM parts")
        if cursor.fetchone()['count'] == 0:
            try:
                import database_data
                for p in database_data.SEED_PARTS:
                    cursor.execute("""
                        INSERT INTO parts (id, name, category, oem_number, brand, condition_type, description, base_price, price_inr, image_url, warranty, specs_json, compatibility_json)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """, (
                        p['id'], p['name'], p['category'], p.get('oem_number', ''), p['brand'],
                        p.get('condition_type', 'New OEM'), p['description'], p['base_price'],
                        p.get('price_inr', p['base_price'] * 83), p['image_url'], p.get('warranty', ''),
                        json.dumps(p.get('specs', {})), json.dumps(p.get('compatibility', []))
                    ))
                    for o in p.get('offers', []):
                        cursor.execute("""
                            INSERT INTO part_offers (part_id, seller_name, seller_location, seller_rating, seller_reviews, condition, price, price_inr, delivery_charge, delivery_days, stock_status, warranty, return_policy, source_type, source_url)
                            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                        """, (
                            p['id'], o['seller_name'], o['seller_location'], o.get('seller_rating', 4.5),
                            o.get('seller_reviews', 50), o['condition'], o['price'], o.get('price_inr', o['price'] * 83),
                            o.get('delivery_charge', 0.0), o.get('delivery_days', 2), o.get('stock_status', 'In Stock'),
                            o.get('warranty', ''), o.get('return_policy', ''), o.get('source_type', 'Verified Distributor'),
                            o.get('source_url', '')
                        ))
                conn.commit()
            except Exception as e:
                pass

        # Seed service providers directory if empty
        cursor.execute("SELECT COUNT(*) as count FROM service_providers")
        if cursor.fetchone()['count'] == 0:
            try:
                import database_data
                for sp in database_data.SEED_PROVIDERS:
                    cursor.execute("""
                        INSERT INTO service_providers (id, name, category, provider_type, address, city, pin_code, lat, lng, phone, website, rating, reviews_count, rating_source, hours, specialties_json, services_offered_json, verified)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """, (
                        sp['id'], sp['name'], sp['category'], sp['provider_type'], sp['address'],
                        sp['city'], sp.get('pin_code', ''), sp['lat'], sp['lng'], sp.get('phone', ''),
                        sp.get('website', ''), sp.get('rating', 4.8), sp.get('reviews_count', 100),
                        sp.get('rating_source', 'Verified Customer Reviews'), sp.get('hours', ''),
                        json.dumps(sp.get('specialties', [])), json.dumps(sp.get('services_offered', [])), 1
                    ))
                conn.commit()
            except Exception as e:
                pass


# ==========================================
# User Auth Queries
# ==========================================

def create_user(username: str, email: str, password: str, full_name: str) -> Dict[str, Any]:
    """Create a new user account with hashed password and input validation."""
    username = (username or '').strip().lower()
    email = (email or '').strip().lower()
    full_name = (full_name or '').strip()

    if not username or not email or not password:
        raise ValueError("Username, email, and password are required.")

    if len(password) < 6:
        raise ValueError("Password must be at least 6 characters.")

    email_regex = re.compile(r'^[\w\.-]+@[\w\.-]+\.\w+$')
    if not email_regex.match(email):
        raise ValueError("Invalid email address format.")

    if not re.match(r'^[a-zA-Z0-9_.-]{3,30}$', username):
        raise ValueError("Username must be between 3 and 30 alphanumeric characters.")

    password_hash = generate_password_hash(password)

    with get_db() as conn:
        cursor = conn.cursor()
        try:
            cursor.execute("""
                INSERT INTO users (username, email, password_hash, full_name)
                VALUES (?, ?, ?, ?)
            """, (username, email, password_hash, full_name or username))
            conn.commit()
            return {
                "id": cursor.lastrowid,
                "username": username,
                "email": email,
                "full_name": full_name or username
            }
        except sqlite3.IntegrityError as e:
            if 'username' in str(e):
                raise ValueError("Username is already taken.")
            elif 'email' in str(e):
                raise ValueError("Email is already registered.")
            raise ValueError(f"Registration failed: {e}")


def authenticate_user(credential: str, password: str) -> Optional[Dict[str, Any]]:
    """Authenticate a user by username or email."""
    credential = credential.strip().lower()
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT id, username, email, password_hash, full_name
            FROM users
            WHERE lower(email) = ? OR lower(username) = ?
        """, (credential, credential))
        user = cursor.fetchone()

        if user and check_password_hash(user['password_hash'], password):
            return {
                "id": user['id'],
                "username": user['username'],
                "email": user['email'],
                "full_name": user['full_name']
            }
        return None


def get_user_by_id(user_id: int) -> Optional[Dict[str, Any]]:
    """Retrieve user details by ID."""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, username, email, full_name, created_at FROM users WHERE id = ?", (user_id,))
        row = cursor.fetchone()
        if row:
            return dict(row)
        return None


# ==========================================
# Vehicle Queries
# ==========================================

def _clamp_car_metrics(car_data: Dict[str, Any], existing: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Sanitize and validate vehicle attributes and mechanical telemetry bounds."""
    existing = existing or {}

    make = (car_data.get('make') or car_data.get('carName') or existing.get('make', '')).strip()
    model = (car_data.get('model') or existing.get('model', '')).strip()
    if not model and ' ' in make:
        parts = make.split(' ', 1)
        make, model = parts[0], parts[1]
    elif not model:
        model = 'Vehicle'

    try:
        year = int(car_data.get('year', existing.get('year', 2023)))
    except (ValueError, TypeError):
        year = 2023
    year = max(1900, min(2100, year))

    try:
        mileage = int(float(car_data.get('mileage', existing.get('mileage', 50000))))
    except (ValueError, TypeError):
        mileage = 50000
    mileage = max(0, min(1000000, mileage))

    try:
        rpm = int(float(car_data.get('rpm', existing.get('rpm', 2500))))
    except (ValueError, TypeError):
        rpm = 2500
    rpm = max(0, min(10000, rpm))

    try:
        temperature = int(float(car_data.get('temperature', existing.get('temperature', 85))))
    except (ValueError, TypeError):
        temperature = 85
    temperature = max(-40, min(200, temperature))

    try:
        oil_level = int(float(car_data.get('oil_level', existing.get('oil_level', 90))))
    except (ValueError, TypeError):
        oil_level = 90
    oil_level = max(0, min(100, oil_level))

    engine = (car_data.get('engine') or existing.get('engine', 'Petrol')).strip()
    color = (car_data.get('color') or existing.get('color', 'Silver')).strip()
    license_plate = (car_data.get('license_plate') or existing.get('license_plate', '')).strip()
    notes = (car_data.get('notes') or existing.get('notes', '')).strip()
    status = (car_data.get('status') or existing.get('status', 'Good')).strip()

    return {
        "make": make,
        "model": model,
        "year": year,
        "mileage": mileage,
        "engine": engine,
        "color": color,
        "license_plate": license_plate,
        "notes": notes,
        "status": status,
        "rpm": rpm,
        "temperature": temperature,
        "oil_level": oil_level
    }


def get_cars_for_user(user_id: Optional[int]) -> List[Dict[str, Any]]:
    """
    Get all cars belonging to a specific user.
    If user_id is None (guest session), returns public demo vehicles or unassigned fleet.
    """
    with get_db() as conn:
        cursor = conn.cursor()
        if user_id is not None:
            cursor.execute("""
                SELECT id, user_id, make, model, year, mileage, engine, color, license_plate, notes, status, rpm, temperature, oil_level, created_at, updated_at
                FROM cars
                WHERE user_id = ?
                ORDER BY id DESC
            """, (user_id,))
        else:
            # Guest sees demo vehicles or unassigned fleet cars
            cursor.execute("""
                SELECT id, user_id, make, model, year, mileage, engine, color, license_plate, notes, status, rpm, temperature, oil_level, created_at, updated_at
                FROM cars
                WHERE user_id IS NULL OR user_id = (SELECT id FROM users WHERE email = 'arshid@carbot.ai' LIMIT 1)
                ORDER BY id DESC
            """)
        return [dict(row) for row in cursor.fetchall()]


def get_car_by_id(car_id: int, user_id: Optional[int] = None) -> Optional[Dict[str, Any]]:
    """Get a single car by its ID with strict ownership validation."""
    with get_db() as conn:
        cursor = conn.cursor()
        if user_id is not None:
            cursor.execute("SELECT * FROM cars WHERE id = ? AND user_id = ?", (car_id, user_id))
        else:
            cursor.execute("""
                SELECT * FROM cars
                WHERE id = ? AND (user_id IS NULL OR user_id = (SELECT id FROM users WHERE email = 'arshid@carbot.ai' LIMIT 1))
            """, (car_id,))
        row = cursor.fetchone()
        return dict(row) if row else None


def add_car_to_db(car_data: Dict[str, Any], user_id: Optional[int] = None) -> Dict[str, Any]:
    """Add a new vehicle to the database with bounds validation."""
    m = _clamp_car_metrics(car_data)

    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO cars (user_id, make, model, year, mileage, engine, color, license_plate, notes, status, rpm, temperature, oil_level)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (user_id, m['make'], m['model'], m['year'], m['mileage'], m['engine'], m['color'], m['license_plate'], m['notes'], m['status'], m['rpm'], m['temperature'], m['oil_level']))
        conn.commit()
        car_id = cursor.lastrowid

        return get_car_by_id(car_id, user_id)


def update_car_in_db(car_id: int, car_data: Dict[str, Any], user_id: Optional[int] = None) -> Optional[Dict[str, Any]]:
    """
    Update an existing vehicle in the database.
    Prevents unauthorized modification of another user's vehicles.
    """
    existing = get_car_by_id(car_id, user_id)
    if not existing:
        return None

    # Guests cannot modify vehicles belonging to registered users
    if user_id is None and existing.get('user_id') is not None:
        return None

    m = _clamp_car_metrics(car_data, existing)

    with get_db() as conn:
        cursor = conn.cursor()
        if user_id is not None:
            cursor.execute("""
                UPDATE cars SET
                    make = ?, model = ?, year = ?, mileage = ?, engine = ?,
                    color = ?, license_plate = ?, notes = ?, status = ?,
                    rpm = ?, temperature = ?, oil_level = ?, updated_at = CURRENT_TIMESTAMP
                WHERE id = ? AND user_id = ?
            """, (m['make'], m['model'], m['year'], m['mileage'], m['engine'], m['color'], m['license_plate'], m['notes'], m['status'], m['rpm'], m['temperature'], m['oil_level'], car_id, user_id))
        else:
            cursor.execute("""
                UPDATE cars SET
                    make = ?, model = ?, year = ?, mileage = ?, engine = ?,
                    color = ?, license_plate = ?, notes = ?, status = ?,
                    rpm = ?, temperature = ?, oil_level = ?, updated_at = CURRENT_TIMESTAMP
                WHERE id = ? AND user_id IS NULL
            """, (m['make'], m['model'], m['year'], m['mileage'], m['engine'], m['color'], m['license_plate'], m['notes'], m['status'], m['rpm'], m['temperature'], m['oil_level'], car_id))
        conn.commit()
        return get_car_by_id(car_id, user_id)


def delete_car_from_db(car_id: int, user_id: Optional[int] = None) -> bool:
    """
    Delete a vehicle from the database.
    Guests can only delete unassigned vehicles (user_id IS NULL).
    """
    with get_db() as conn:
        cursor = conn.cursor()
        if user_id is not None:
            cursor.execute("DELETE FROM cars WHERE id = ? AND user_id = ?", (car_id, user_id))
        else:
            # Guests can NEVER delete registered user cars
            cursor.execute("DELETE FROM cars WHERE id = ? AND user_id IS NULL", (car_id,))
        conn.commit()
        return cursor.rowcount > 0


# ==========================================
# Orders Queries (Parts Shop)
# ==========================================

def create_order_in_db(order_data: Dict[str, Any], user_id: Optional[int] = None) -> Dict[str, Any]:
    """Store an order from the parts shop in the database."""
    import uuid
    order_number = f"CB-{uuid.uuid4().hex[:8].upper()}"
    items = order_data.get('items', [])
    total_amount = float(order_data.get('total_amount', 0.0))
    shipping_name = (order_data.get('shipping_name') or 'Customer').strip()
    shipping_address = (order_data.get('shipping_address') or 'Standard Delivery').strip()

    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO orders (user_id, order_number, total_amount, items_json, shipping_name, shipping_address)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (user_id, order_number, total_amount, json.dumps(items), shipping_name, shipping_address))
        conn.commit()
        order_id = cursor.lastrowid

        return {
            "id": order_id,
            "order_number": order_number,
            "total_amount": total_amount,
            "items": items,
            "status": "Confirmed",
            "shipping_name": shipping_name,
            "shipping_address": shipping_address
        }


# ==========================================
# Spare Parts & Multi-Seller Offers Queries
# ==========================================

def get_all_parts(category: Optional[str] = None, query: Optional[str] = None, make: Optional[str] = None, model: Optional[str] = None, year: Optional[int] = None, limit: int = 50, offset: int = 0) -> List[Dict[str, Any]]:
    """Retrieve spare parts with multi-seller offers and compatibility filtering."""
    with get_db() as conn:
        cursor = conn.cursor()
        sql = "SELECT * FROM parts WHERE in_stock = 1"
        params = []

        if category and category.lower() != 'all':
            sql += " AND LOWER(category) = LOWER(?)"
            params.append(category)

        if query:
            q = f"%{query.strip().lower()}%"
            sql += " AND (LOWER(name) LIKE ? OR LOWER(brand) LIKE ? OR LOWER(oem_number) LIKE ? OR LOWER(description) LIKE ?)"
            params.extend([q, q, q, q])

        sql += " ORDER BY base_price ASC LIMIT ? OFFSET ?"
        params.extend([limit, offset])

        cursor.execute(sql, params)
        rows = cursor.fetchall()
        parts = []

        for row in rows:
            p = dict(row)
            try:
                p['specs'] = json.loads(p.get('specs_json') or '{}')
            except Exception:
                p['specs'] = {}
            try:
                p['compatibility'] = json.loads(p.get('compatibility_json') or '[]')
            except Exception:
                p['compatibility'] = []

            # Check fitment if vehicle details provided
            fitment_status = "Fitment Verification Required"
            is_compatible = True
            if make:
                make_l = make.strip().lower()
                matched = False
                for comp in p['compatibility']:
                    c_make = comp.get('make', '').lower()
                    if c_make == 'universal' or c_make == make_l:
                        if model:
                            m_models = [m.lower() for m in comp.get('models', [])]
                            if any(model.strip().lower() in m_name for m_name in m_models) or 'all' in str(m_models):
                                if year and comp.get('years'):
                                    if year in comp['years'] or 'all' in str(comp['years']):
                                        matched = True
                                        fitment_status = "Verified Fit"
                                        break
                                else:
                                    matched = True
                                    fitment_status = "Verified Fit"
                                    break
                        else:
                            matched = True
                            fitment_status = "Verified Fit"
                            break
                if not matched:
                    is_compatible = False
                    fitment_status = "Incompatible / Check OEM"

            p['fitment_status'] = fitment_status
            p['is_compatible'] = is_compatible

            # Attach lowest offer price and offer count
            cursor.execute("SELECT COUNT(*) as offer_count, MIN(price) as min_price FROM part_offers WHERE part_id = ?", (p['id'],))
            offer_stats = cursor.fetchone()
            p['offers_count'] = offer_stats['offer_count'] if offer_stats else 0
            p['lowest_offer_price'] = offer_stats['min_price'] if offer_stats and offer_stats['min_price'] else p['base_price']

            parts.append(p)

        return parts


def get_part_by_id(part_id: str) -> Optional[Dict[str, Any]]:
    """Retrieve full part details and all available multi-seller offers."""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM parts WHERE id = ?", (part_id,))
        row = cursor.fetchone()
        if not row:
            return None

        p = dict(row)
        try:
            p['specs'] = json.loads(p.get('specs_json') or '{}')
        except Exception:
            p['specs'] = {}
        try:
            p['compatibility'] = json.loads(p.get('compatibility_json') or '[]')
        except Exception:
            p['compatibility'] = []

        # Get all seller offers
        cursor.execute("SELECT * FROM part_offers WHERE part_id = ? ORDER BY price ASC", (part_id,))
        offer_rows = cursor.fetchall()
        p['offers'] = [dict(o) for o in offer_rows]
        return p


def get_part_offers(part_id: str) -> List[Dict[str, Any]]:
    """Fetch all multi-seller offers for a given part."""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM part_offers WHERE part_id = ? ORDER BY price ASC", (part_id,))
        return [dict(o) for o in cursor.fetchall()]


def check_part_fitment(part_id: str, make: str, model: str, year: int, engine: Optional[str] = None) -> Dict[str, Any]:
    """Verify exact fitment between a car and a part ID."""
    part = get_part_by_id(part_id)
    if not part:
        return {"ok": False, "error": "Part not found"}

    compat_list = part.get('compatibility', [])
    make_clean = (make or "").strip().lower()
    model_clean = (model or "").strip().lower()

    for comp in compat_list:
        c_make = comp.get('make', '').lower()
        if c_make == 'universal':
            return {
                "ok": True,
                "compatible": True,
                "badge": "Universal Fit",
                "status": "Verified Universal Fit",
                "message": f"This {part['name']} has verified universal fitment across all standard vehicles."
            }
        if c_make == make_clean:
            models_list = [m.lower() for m in comp.get('models', [])]
            if any(model_clean in m for m in models_list):
                years_list = comp.get('years', [])
                if not years_list or year in years_list:
                    return {
                        "ok": True,
                        "compatible": True,
                        "badge": "Verified Fit",
                        "status": "Verified Exact Fit",
                        "message": f"Verified match for {year} {make} {model}. OEM Spec: {part.get('oem_number', 'Genuine OEM')}."
                    }

    return {
        "ok": True,
        "compatible": False,
        "badge": "Incompatible",
        "status": "Requires Verification / Potential Mismatch",
        "message": f"This part is not explicitly listed for {year} {make} {model}. Requires verification with your 17-character VIN (Vehicle Identification Number) or OEM part number before ordering."
    }


# ==========================================
# Service Providers & Workshop Directory
# ==========================================

def get_all_service_providers(category: Optional[str] = None, query: Optional[str] = None, lat: Optional[float] = None, lng: Optional[float] = None, radius_km: Optional[float] = None, limit: int = 50) -> List[Dict[str, Any]]:
    """Retrieve service providers with distance calculations and radius filtering."""
    import math

    def calc_dist(lat1, lon1, lat2, lon2):
        R = 6371.0
        dlat = math.radians(lat2 - lat1)
        dlon = math.radians(lon2 - lon1)
        a = math.sin(dlat / 2.0)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2.0)**2
        c = 2.0 * math.atan2(math.sqrt(a), math.sqrt(1.0 - a))
        return round(R * c, 2)

    with get_db() as conn:
        cursor = conn.cursor()
        sql = "SELECT * FROM service_providers WHERE verified = 1"
        params = []

        if category and category.lower() != 'all':
            sql += " AND (LOWER(category) = LOWER(?) OR LOWER(provider_type) = LOWER(?))"
            params.extend([category, category])

        if query:
            q = f"%{query.strip().lower()}%"
            sql += " AND (LOWER(name) LIKE ? OR LOWER(address) LIKE ? OR LOWER(city) LIKE ? OR LOWER(specialties_json) LIKE ?)"
            params.extend([q, q, q, q])

        cursor.execute(sql, params)
        rows = cursor.fetchall()
        providers = []

        for row in rows:
            p = dict(row)
            try:
                p['specialties'] = json.loads(p.get('specialties_json') or '[]')
            except Exception:
                p['specialties'] = []
            try:
                p['services_offered'] = json.loads(p.get('services_offered_json') or '[]')
            except Exception:
                p['services_offered'] = []

            # Calculate distance if GPS coordinates provided
            if lat is not None and lng is not None:
                dist = calc_dist(lat, lng, p['lat'], p['lng'])
                p['distance_km'] = dist
                p['distance_str'] = f"{dist} km away"
                if radius_km is not None and dist > radius_km:
                    continue
            else:
                p['distance_km'] = None
                p['distance_str'] = "Location not set"

            p['source'] = "CarBot Verified Directory"
            p['is_demo_seed'] = True
            p['record_notice'] = "Benchmark Demonstration Directory"
            providers.append(p)

        if lat is not None and lng is not None:
            providers.sort(key=lambda x: (x['distance_km'] is None, x['distance_km']))

        return providers[:limit]


def get_service_provider_by_id(provider_id: str) -> Optional[Dict[str, Any]]:
    """Retrieve full provider profile by ID."""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM service_providers WHERE id = ?", (provider_id,))
        row = cursor.fetchone()
        if not row:
            return None
        p = dict(row)
        try:
            p['specialties'] = json.loads(p.get('specialties_json') or '[]')
        except Exception:
            p['specialties'] = []
        try:
            p['services_offered'] = json.loads(p.get('services_offered_json') or '[]')
        except Exception:
            p['services_offered'] = []
        return p


# ==========================================
# Service Requests & Quotes Workflow
# ==========================================

def create_service_request(user_id: Optional[int], provider_id: str, provider_name: str, vehicle_info: str, service_category: str, problem_description: str, contact_name: str, contact_phone: str, contact_email: str, preferred_date: Optional[str] = None, estimated_cost: Optional[float] = None) -> Dict[str, Any]:
    """Submit a service enquiry or quote request to a workshop."""
    import uuid
    req_number = f"REQ-{uuid.uuid4().hex[:8].upper()}"

    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO service_requests (
                request_number, user_id, provider_id, provider_name, vehicle_info,
                service_category, problem_description, preferred_date,
                contact_name, contact_phone, contact_email, estimated_cost
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            req_number, user_id, provider_id, provider_name, vehicle_info,
            service_category, problem_description, preferred_date or "Flexible",
            contact_name, contact_phone, contact_email, estimated_cost
        ))
        conn.commit()
        return {
            "id": cursor.lastrowid,
            "request_number": req_number,
            "provider_name": provider_name,
            "vehicle_info": vehicle_info,
            "service_category": service_category,
            "status": "Pending",
            "message": "Quote request submitted successfully! The workshop will review and contact you."
        }


def get_user_service_requests(user_id: Optional[int]) -> List[Dict[str, Any]]:
    """Fetch submitted service requests for an authenticated user with strict session isolation."""
    with get_db() as conn:
        cursor = conn.cursor()
        if user_id:
            cursor.execute("SELECT * FROM service_requests WHERE user_id = ? ORDER BY created_at DESC", (user_id,))
        else:
            cursor.execute("SELECT * FROM service_requests WHERE user_id IS NULL ORDER BY created_at DESC LIMIT 20")
        return [dict(r) for r in cursor.fetchall()]


# ==========================================
# Digital Vehicle Service History
# ==========================================

def add_service_history_record(user_id: int, car_id: int, service_date: str, service_type: str, mileage: int, cost: float, workshop_name: str, notes: str = "") -> Dict[str, Any]:
    """Log an official maintenance or repair entry in the car's digital service book."""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO service_history (user_id, car_id, service_date, service_type, mileage, cost, workshop_name, notes)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (user_id, car_id, service_date, service_type, int(mileage), float(cost), workshop_name, notes))
        conn.commit()
        return {
            "id": cursor.lastrowid,
            "car_id": car_id,
            "service_date": service_date,
            "service_type": service_type,
            "mileage": mileage,
            "cost": cost,
            "workshop_name": workshop_name,
            "notes": notes
        }


def get_car_service_history(car_id: int, user_id: Optional[int] = None) -> List[Dict[str, Any]]:
    """Retrieve service logs for a car with strict ownership isolation."""
    with get_db() as conn:
        cursor = conn.cursor()
        if user_id is not None:
            cursor.execute("""
                SELECT sh.* FROM service_history sh
                JOIN cars c ON sh.car_id = c.id
                WHERE sh.car_id = ? AND c.user_id = ?
                ORDER BY sh.service_date DESC
            """, (car_id, user_id))
        else:
            cursor.execute("""
                SELECT sh.* FROM service_history sh
                JOIN cars c ON sh.car_id = c.id
                WHERE sh.car_id = ? AND (c.user_id IS NULL OR c.user_id = (SELECT id FROM users WHERE email = 'arshid@carbot.ai' LIMIT 1))
                ORDER BY sh.service_date DESC
            """, (car_id,))
        return [dict(r) for r in cursor.fetchall()]


def update_service_history_record(record_id: int, data: Dict[str, Any], user_id: Optional[int] = None) -> Optional[Dict[str, Any]]:
    """Update an existing service record with ownership check."""
    with get_db() as conn:
        cursor = conn.cursor()
        if user_id is not None:
            cursor.execute("""
                SELECT sh.id FROM service_history sh
                JOIN cars c ON sh.car_id = c.id
                WHERE sh.id = ? AND (sh.user_id = ? OR c.user_id = ?)
            """, (record_id, user_id, user_id))
        else:
            cursor.execute("""
                SELECT sh.id FROM service_history sh
                JOIN cars c ON sh.car_id = c.id
                WHERE sh.id = ? AND (c.user_id IS NULL OR c.user_id = (SELECT id FROM users WHERE email = 'arshid@carbot.ai' LIMIT 1))
            """, (record_id,))
        row = cursor.fetchone()
        if not row:
            return None

        fields = []
        params = []
        if 'service_date' in data:
            fields.append("service_date = ?")
            params.append(str(data['service_date']).strip())
        if 'service_type' in data:
            fields.append("service_type = ?")
            params.append(str(data['service_type']).strip())
        if 'mileage' in data:
            fields.append("mileage = ?")
            params.append(max(0, int(float(data['mileage']))))
        if 'cost' in data:
            fields.append("cost = ?")
            params.append(max(0.0, float(data['cost'])))
        if 'workshop_name' in data:
            fields.append("workshop_name = ?")
            params.append(str(data['workshop_name']).strip())
        if 'notes' in data:
            fields.append("notes = ?")
            params.append(str(data['notes']).strip())

        if not fields:
            return None

        params.append(record_id)
        cursor.execute(f"UPDATE service_history SET {', '.join(fields)} WHERE id = ?", params)
        conn.commit()

        cursor.execute("SELECT * FROM service_history WHERE id = ?", (record_id,))
        updated = cursor.fetchone()
        return dict(updated) if updated else None


def delete_service_history_record(record_id: int, user_id: Optional[int] = None) -> bool:
    """Delete a service record with ownership check."""
    with get_db() as conn:
        cursor = conn.cursor()
        if user_id is not None:
            cursor.execute("""
                SELECT sh.id FROM service_history sh
                JOIN cars c ON sh.car_id = c.id
                WHERE sh.id = ? AND (sh.user_id = ? OR c.user_id = ?)
            """, (record_id, user_id, user_id))
        else:
            cursor.execute("""
                SELECT sh.id FROM service_history sh
                JOIN cars c ON sh.car_id = c.id
                WHERE sh.id = ? AND (c.user_id IS NULL OR c.user_id = (SELECT id FROM users WHERE email = 'arshid@carbot.ai' LIMIT 1))
            """, (record_id,))
        row = cursor.fetchone()
        if not row:
            return False

        cursor.execute("DELETE FROM service_history WHERE id = ?", (record_id,))
        conn.commit()
        return cursor.rowcount > 0


# ==========================================
# Contact Inquiries & Platform Helpers
# ==========================================

def save_contact_inquiry(name: str, email: str, mobile: str, subject: str, reason: str,
                         message: str, ip_address: str = '', user_agent: str = '',
                         email_sent: int = 0) -> int:
    """Save an inbound contact inquiry to the database and return its primary key ID."""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO contact_inquiries (name, email, mobile, subject, reason, message, ip_address, user_agent, email_sent)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (name.strip(), email.strip(), mobile.strip(), subject.strip(), reason.strip(),
              message.strip(), ip_address, user_agent, int(email_sent)))
        conn.commit()
        return cursor.lastrowid


def get_contact_inquiries(limit: int = 50) -> List[Dict[str, Any]]:
    """Retrieve recent contact inquiries for audit and administration."""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT * FROM contact_inquiries ORDER BY created_at DESC LIMIT ?
        """, (limit,))
        return [dict(row) for row in cursor.fetchall()]


def update_contact_inquiry_email_status(inquiry_id: int, email_sent: int) -> bool:
    """Update email dispatch status for an inquiry."""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("UPDATE contact_inquiries SET email_sent = ? WHERE id = ?", (int(email_sent), inquiry_id))
        conn.commit()
        return cursor.rowcount > 0


def log_user_activity(action: str, user_id: Optional[int] = None, details: Optional[Dict[str, Any]] = None,
                      ip_address: str = '') -> int:
    """Record a user or system event in the audit trail."""
    with get_db() as conn:
        cursor = conn.cursor()
        details_str = json.dumps(details) if details else None
        cursor.execute("""
            INSERT INTO user_activity (user_id, action, details_json, ip_address)
            VALUES (?, ?, ?, ?)
        """, (user_id, action, details_str, ip_address))
        conn.commit()
        return cursor.lastrowid


def get_app_setting(key: str, default: Any = None) -> Any:
    """Retrieve an application setting value by key."""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT value FROM app_settings WHERE key = ?", (key,))
        row = cursor.fetchone()
        return row['value'] if row else default


def set_app_setting(key: str, value: str, description: str = '') -> bool:
    """Set or update an application setting key-value pair."""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO app_settings (key, value, description, updated_at)
            VALUES (?, ?, ?, CURRENT_TIMESTAMP)
            ON CONFLICT(key) DO UPDATE SET
                value = excluded.value,
                description = excluded.description,
                updated_at = CURRENT_TIMESTAMP
        """, (key, str(value), description))
        conn.commit()
        return True


# Auto-initialize database on import
try:
    init_db()
except Exception as e:
    logger.error("Auto-initialization of database failed during module import: %s", e)
    raise
