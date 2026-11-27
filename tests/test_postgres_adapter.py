"""
Tests for CarBot Multi-Backend Database Architecture (SQLite & PostgreSQL).
Verifies:
1. Backend auto-detection (Postgres vs SQLite)
2. Safe SQL placeholder translation (? -> %s)
3. Auto-increment RETURNING id query detection
4. DictRow hybrid dict/tuple wrapper
5. Mocked PostgreSQL connection pool, transaction lifecycle & lastrowid emulation
6. SQLite backward-compatibility & CRUD operations
Owner: Arshid Ahmad Malik | CarBot 2.4.0
"""

import os
import unittest
import unittest.mock as mock
import tempfile
import sqlite3

import database
from database import (
    DictRow,
    _translate_sql_placeholders,
    _should_append_returning_id,
    PostgresCursorWrapper,
    PostgresConnectionWrapper,
    get_database_backend,
    get_db_path,
    is_serverless_environment
)


class TestBackendDetection(unittest.TestCase):
    """Test environment-based database backend selection."""

    def test_postgres_url_detection(self):
        with mock.patch.dict(os.environ, {'DATABASE_URL': 'postgresql://user:pass@ep-cool.neon.tech/neondb'}):
            self.assertEqual(get_database_backend(), 'postgres')
            self.assertEqual(get_db_path(), 'postgresql://user:pass@ep-cool.neon.tech/neondb')

    def test_legacy_postgres_prefix_detection(self):
        with mock.patch.dict(os.environ, {'DATABASE_URL': 'postgres://supabase_user:secret@db.supabase.co:5432/postgres'}):
            self.assertEqual(get_database_backend(), 'postgres')
            self.assertEqual(get_db_path(), 'postgres://supabase_user:secret@db.supabase.co:5432/postgres')

    def test_sqlite_url_detection(self):
        with mock.patch.dict(os.environ, {'DATABASE_URL': 'sqlite:///custom_db.db'}):
            self.assertEqual(get_database_backend(), 'sqlite')
            self.assertEqual(get_db_path(), 'custom_db.db')

    def test_default_sqlite_when_no_url(self):
        env_clean = {k: v for k, v in os.environ.items() if k not in ('DATABASE_URL', 'DATABASE_PATH', 'VERCEL', 'AWS_LAMBDA_FUNCTION_NAME')}
        with mock.patch.dict(os.environ, env_clean, clear=True):
            self.assertEqual(get_database_backend(), 'sqlite')
            path = get_db_path()
            self.assertTrue(path.endswith('carbot.db'))
            self.assertFalse(is_serverless_environment())


class TestSQLTranslation(unittest.TestCase):
    """Test SQL query translation between SQLite and PostgreSQL parameter formats."""

    def test_placeholder_translation_simple(self):
        sql = "SELECT * FROM users WHERE email = ? AND username = ?"
        translated = _translate_sql_placeholders(sql)
        self.assertEqual(translated, "SELECT * FROM users WHERE email = %s AND username = %s")

    def test_placeholder_translation_with_literal_question_mark(self):
        sql = "SELECT * FROM cars WHERE notes = 'What is wrong?' AND make = ?"
        translated = _translate_sql_placeholders(sql)
        self.assertEqual(translated, "SELECT * FROM cars WHERE notes = 'What is wrong?' AND make = %s")

    def test_returning_id_detection_for_auto_tables(self):
        auto_tables = ['users', 'cars', 'orders', 'service_requests', 'service_history', 'contact_inquiries', 'user_activity']
        for table in auto_tables:
            query = f"INSERT INTO {table} (col1, col2) VALUES (?, ?)"
            self.assertTrue(_should_append_returning_id(query), f"Failed for table {table}")

    def test_returning_id_not_appended_for_non_auto_or_existing(self):
        self.assertFalse(_should_append_returning_id("INSERT INTO parts (id, name) VALUES (?, ?)"))
        self.assertFalse(_should_append_returning_id("INSERT INTO app_settings (key, value) VALUES (?, ?)"))
        self.assertFalse(_should_append_returning_id("SELECT * FROM users WHERE id = 1"))
        self.assertFalse(_should_append_returning_id("INSERT INTO users (name) VALUES (?) RETURNING id"))


class TestDictRow(unittest.TestCase):
    """Test the DictRow hybrid row wrapper."""

    def setUp(self):
        self.keys = ['id', 'username', 'email', 'full_name']
        self.values = [42, 'arshid', 'arshid@carbot.ai', 'Arshid Ahmad Malik']
        self.row = DictRow(self.keys, self.values)

    def test_key_access(self):
        self.assertEqual(self.row['id'], 42)
        self.assertEqual(self.row['email'], 'arshid@carbot.ai')
        self.assertEqual(self.row.get('full_name'), 'Arshid Ahmad Malik')
        self.assertIsNone(self.row.get('non_existent'))

    def test_positional_access(self):
        self.assertEqual(self.row[0], 42)
        self.assertEqual(self.row[1], 'arshid')
        self.assertEqual(self.row[2], 'arshid@carbot.ai')

    def test_dict_conversion(self):
        d = dict(self.row)
        self.assertIsInstance(d, dict)
        self.assertEqual(d['username'], 'arshid')
        self.assertEqual(len(self.row.keys()), 4)


class TestMockPostgresAdapter(unittest.TestCase):
    """Test the PostgreSQL cursor and connection wrapper using mock objects."""

    def test_cursor_executes_with_translated_placeholders(self):
        mock_raw_cursor = mock.MagicMock()
        mock_raw_cursor.description = [('id',), ('username',)]
        mock_raw_cursor.fetchone.return_value = (101, 'testuser')

        wrapper = PostgresCursorWrapper(mock_raw_cursor)
        wrapper.execute("SELECT * FROM users WHERE email = ?", ('test@example.com',))

        # Check raw cursor was called with %s
        mock_raw_cursor.execute.assert_called_once_with(
            "SELECT * FROM users WHERE email = %s", ('test@example.com',)
        )
        row = wrapper.fetchone()
        self.assertIsInstance(row, DictRow)
        self.assertEqual(row['id'], 101)
        self.assertEqual(row[0], 101)

    def test_cursor_lastrowid_with_returning_id(self):
        mock_raw_cursor = mock.MagicMock()
        mock_raw_cursor.description = [('id',)]
        mock_raw_cursor.fetchone.return_value = (777,)

        wrapper = PostgresCursorWrapper(mock_raw_cursor)
        wrapper.execute("INSERT INTO cars (make, model) VALUES (?, ?)", ('Tesla', 'Model 3'))

        # Check RETURNING id was appended
        expected_sql = "INSERT INTO cars (make, model) VALUES (%s, %s) RETURNING id;"
        mock_raw_cursor.execute.assert_called_once_with(expected_sql, ('Tesla', 'Model 3'))
        self.assertEqual(wrapper.lastrowid, 777)

    def test_connection_wrapper_commit_and_cleanup(self):
        mock_raw_conn = mock.MagicMock()
        mock_pool = mock.MagicMock()
        mock_pool.closed = False

        conn_wrapper = PostgresConnectionWrapper(mock_raw_conn, mock_pool)
        conn_wrapper.commit()
        mock_raw_conn.commit.assert_called_once()

        conn_wrapper.close()
        mock_pool.putconn.assert_called_once_with(mock_raw_conn)


class TestSQLiteCompatibilityEndToEnd(unittest.TestCase):
    """Test full CRUD operations on SQLite to ensure zero regressions in local development."""

    def setUp(self):
        self.temp_db_fd, self.temp_db_path = tempfile.mkstemp(suffix='.db')
        os.close(self.temp_db_fd)
        os.environ['DATABASE_PATH'] = self.temp_db_path
        if 'DATABASE_URL' in os.environ:
            del os.environ['DATABASE_URL']
        database.init_db()

    def tearDown(self):
        if os.path.exists(self.temp_db_path):
            try:
                os.remove(self.temp_db_path)
            except Exception:
                pass

    def test_user_creation_and_auth(self):
        user = database.create_user("qa_tester", "qa@carbot.ai", "SecurePass123!", "QA Engineer")
        self.assertIsNotNone(user['id'])
        self.assertEqual(user['username'], 'qa_tester')

        auth_user = database.authenticate_user("qa@carbot.ai", "SecurePass123!")
        self.assertIsNotNone(auth_user)
        self.assertEqual(auth_user['id'], user['id'])

    def test_car_crud_operations(self):
        car_data = {
            'make': 'Audi',
            'model': 'RS6 Avant',
            'year': 2023,
            'mileage': 18000,
            'color': 'Nardo Grey',
            'status': 'Good'
        }
        added = database.add_car_to_db(car_data, user_id=None)
        car_id = added['id']
        self.assertIsNotNone(car_id)

        fetched = database.get_car_by_id(car_id)
        self.assertEqual(fetched['make'], 'Audi')

        updated = database.update_car_in_db(car_id, {'mileage': 20000})
        self.assertEqual(updated['mileage'], 20000)

        deleted = database.delete_car_from_db(car_id)
        self.assertTrue(deleted)
        self.assertIsNone(database.get_car_by_id(car_id))

    def test_contact_inquiry_persistence(self):
        inquiry_id = database.save_contact_inquiry(
            name="John Doe",
            email="john@example.com",
            mobile="+1234567890",
            subject="Service Inquiry",
            reason="Fleet Maintenance",
            message="Hello CarBot team, testing persistence.",
            ip_address="127.0.0.1",
            user_agent="pytest-client"
        )
        self.assertIsNotNone(inquiry_id)
        self.assertGreater(inquiry_id, 0)

        inquiries = database.get_contact_inquiries(limit=10)
        found = any(i['id'] == inquiry_id for i in inquiries)
        self.assertTrue(found)

        status_updated = database.update_contact_inquiry_email_status(inquiry_id, 1)
        self.assertTrue(status_updated)


if __name__ == '__main__':
    unittest.main()
