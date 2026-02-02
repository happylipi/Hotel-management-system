import sqlite3
import os
from contextlib import contextmanager

DATABASE_PATH = os.path.join(os.path.dirname(__file__), '..', '..', 'database', 'hotel.db')

def initialize_database():
    """Initialize the database with schema if it doesn't exist."""
    schema_path = os.path.join(os.path.dirname(__file__), '..', '..', 'database', 'schema.sql')
    
    if not os.path.exists(DATABASE_PATH):
        conn = sqlite3.connect(DATABASE_PATH)
        with open(schema_path, 'r') as f:
            schema = f.read()
        conn.executescript(schema)
        conn.commit()
        conn.close()

@contextmanager
def get_db_connection():
    """Get a database connection as a context manager."""
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        conn.close()

def execute_query(query, params=None, fetch_one=False):
    """Execute a SELECT query and return results."""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        if params:
            cursor.execute(query, params)
        else:
            cursor.execute(query)
        
        if fetch_one:
            return cursor.fetchone()
        return cursor.fetchall()

def execute_update(query, params=None):
    """Execute INSERT, UPDATE, or DELETE query."""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        if params:
            cursor.execute(query, params)
        else:
            cursor.execute(query)
        return cursor.lastrowid

def check_room_availability(room_id, check_in, check_out, exclude_booking_id=None):
    """Check if a room is available for the given dates."""
    query = """
        SELECT COUNT(*) as count FROM bookings 
        WHERE room_id = ? 
        AND status IN ('pending', 'confirmed')
        AND check_in_date < ? 
        AND check_out_date > ?
    """
    params = [room_id, check_out, check_in]
    
    if exclude_booking_id:
        query += " AND id != ?"
        params.append(exclude_booking_id)
    
    result = execute_query(query, params, fetch_one=True)
    return result['count'] == 0
