#!/usr/bin/env python3
"""
CarBot SQLite to PostgreSQL Migration Utility
Transfers local SQLite data to persistent PostgreSQL (Neon, Supabase, AWS RDS).
Preserves existing SQLite data without modification or deletion.
Owner: Arshid Ahmad Malik | CarBot 2.4.0
"""

import os
import sys
import sqlite3
import argparse
import logging
from typing import Dict, Any, List

try:
    from dotenv import load_dotenv
    base_dir = os.path.dirname(os.path.abspath(__file__))
    backend_env = os.path.join(base_dir, 'backend', '.env')
    root_env = os.path.join(base_dir, '.env')
    if os.path.isfile(backend_env):
        load_dotenv(backend_env, override=False)
    if os.path.isfile(root_env):
        load_dotenv(root_env, override=False)
except ImportError:
    pass

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger("CarBot.Migration")

TABLES_IN_ORDER = [
    "users",
    "cars",
    "orders",
    "parts",
    "part_offers",
    "service_providers",
    "service_requests",
    "service_history",
    "contact_inquiries",
    "user_activity",
    "app_settings",
]

SERIAL_TABLES = [
    "users",
    "cars",
    "orders",
    "part_offers",
    "service_requests",
    "service_history",
    "contact_inquiries",
    "user_activity",
]


def migrate_data(sqlite_path: str, pg_url: str, dry_run: bool = False) -> Dict[str, Any]:
    """
    Safely copies data from SQLite into PostgreSQL with sequence alignment.
    Never alters or deletes the source SQLite database.
    """
    if not os.path.isfile(sqlite_path):
        raise FileNotFoundError(f"Source SQLite database not found at: {sqlite_path}")

    # Connect to SQLite (read-only)
    sqlite_conn = sqlite3.connect(f"file:{os.path.abspath(sqlite_path)}?mode=ro", uri=True)
    sqlite_conn.row_factory = sqlite3.Row
    sqlite_cur = sqlite_conn.cursor()

    # Normalize Postgres URL
    normalized_pg_url = pg_url
    if normalized_pg_url.startswith("postgres://"):
        normalized_pg_url = "postgresql://" + normalized_pg_url[len("postgres://") :]

    import psycopg2
    import psycopg2.extras

    pg_conn = psycopg2.connect(normalized_pg_url)
    pg_conn.autocommit = False
    pg_cur = pg_conn.cursor()

    stats = {}

    try:
        # Ensure schema exists in Postgres
        os.environ["DATABASE_URL"] = pg_url
        import database
        database.init_db()

        logger.info("Beginning migration from SQLite [%s] -> PostgreSQL.", sqlite_path)

        for table in TABLES_IN_ORDER:
            # Check source count
            sqlite_cur.execute(f"SELECT * FROM {table}")
            rows = sqlite_cur.fetchall()
            source_count = len(rows)

            if source_count == 0:
                stats[table] = {"source": 0, "migrated": 0, "status": "empty"}
                continue

            col_names = [d[0] for d in sqlite_cur.description]
            cols_clause = ", ".join(col_names)
            placeholders = ", ".join(["%s"] * len(col_names))

            # Conflict target: 'id' for auto-increment/id tables, 'key' for app_settings
            conflict_col = "key" if table == "app_settings" else "id"
            insert_sql = f"""
                INSERT INTO {table} ({cols_clause})
                VALUES ({placeholders})
                ON CONFLICT ({conflict_col}) DO NOTHING
            """

            if not dry_run:
                tuples = [tuple(r[c] for c in col_names) for r in rows]
                psycopg2.extras.execute_batch(pg_cur, insert_sql, tuples)

                # Count rows in target
                pg_cur.execute(f"SELECT COUNT(*) FROM {table}")
                target_count = pg_cur.fetchone()[0]

                stats[table] = {
                    "source": source_count,
                    "target_total": target_count,
                    "status": "migrated",
                }
            else:
                stats[table] = {
                    "source": source_count,
                    "status": "dry-run (ready)",
                }

        # Synchronize PostgreSQL serial sequences so new inserts don't collide
        if not dry_run:
            for table in SERIAL_TABLES:
                try:
                    pg_cur.execute(f"""
                        SELECT setval(
                            pg_get_serial_sequence('{table}', 'id'),
                            COALESCE((SELECT MAX(id) FROM {table}), 1)
                        );
                    """)
                except Exception as seq_err:
                    logger.warning("Could not reset sequence for table %s: %s", table, seq_err)
            pg_conn.commit()
            logger.info("Migration transaction committed successfully.")
        else:
            pg_conn.rollback()
            logger.info("Dry-run complete. No changes written to PostgreSQL.")

    except Exception as e:
        pg_conn.rollback()
        logger.error("Migration failed with error: %s", e)
        raise
    finally:
        sqlite_conn.close()
        pg_conn.close()

    return stats


def main():
    parser = argparse.ArgumentParser(description="Migrate CarBot SQLite data to PostgreSQL.")
    parser.add_argument("--sqlite-path", default="carbot.db", help="Path to source SQLite database")
    parser.add_argument("--pg-url", default=os.environ.get("DATABASE_URL"), help="Target PostgreSQL connection URL")
    parser.add_argument("--dry-run", action="store_true", help="Perform validation without writing data")
    args = parser.parse_args()

    if not args.pg_url:
        logger.error("PostgreSQL URL is required. Provide --pg-url or set DATABASE_URL environment variable.")
        sys.exit(1)

    print("=" * 60)
    print("CARBOT SQLITE -> POSTGRESQL DATA MIGRATION")
    print("=" * 60)
    print(f"Source SQLite: {args.sqlite_path}")
    print(f"Dry Run Mode : {args.dry_run}")
    print("-" * 60)

    try:
        results = migrate_data(args.sqlite_path, args.pg_url, dry_run=args.dry_run)
        print(f"{'TABLE':<22} {'SOURCE ROWS':<14} {'STATUS'}")
        print("-" * 60)
        for tbl, info in results.items():
            print(f"{tbl:<22} {info.get('source', 0):<14} {info.get('status')}")
        print("-" * 60)
        print("Migration completed successfully.")
    except Exception as err:
        print(f"MIGRATION HALTED: {err}")
        sys.exit(1)


if __name__ == "__main__":
    main()
