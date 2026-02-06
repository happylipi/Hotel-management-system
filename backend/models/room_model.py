from backend.database.db import execute_query, execute_update
import sqlite3

class Room:
    def __init__(self, room_number, room_type, capacity, price_per_night, status='available', description=None, id=None):
        self.id = id
        self.room_number = room_number
        self.room_type = room_type
        self.capacity = capacity
        self.price_per_night = price_per_night
        self.status = status
        self.description = description

    def save(self):
        """Save room to database (insert or update)."""
        try:
            if self.id:
                # Update existing room
                query = """
                    UPDATE rooms 
                    SET room_number = ?, room_type = ?, capacity = ?, price_per_night = ?, 
                        status = ?, description = ?, updated_at = CURRENT_TIMESTAMP
                    WHERE id = ?
                """
                execute_update(query, (self.room_number, self.room_type, self.capacity, self.price_per_night,
                                     self.status, self.description, self.id))
                return self.id
            else:
                # Insert new room
                query = """
                    INSERT INTO rooms (room_number, room_type, capacity, price_per_night, status, description)
                    VALUES (?, ?, ?, ?, ?, ?)
                """
                self.id = execute_update(query, (self.room_number, self.room_type, self.capacity, 
                                                self.price_per_night, self.status, self.description))
                return self.id
        except sqlite3.IntegrityError as e:
            if 'UNIQUE constraint failed: rooms.room_number' in str(e):
                raise ValueError(f"Room number '{self.room_number}' already exists")
            raise ValueError(f"Database integrity error: {str(e)}")
        except Exception as e:
            raise ValueError(f"Error saving room: {str(e)}")

    def delete(self):
        """Delete room from database."""
        if self.id:
            query = "DELETE FROM rooms WHERE id = ?"
            execute_update(query, (self.id,))
            return True
        return False

    @staticmethod
    def find_by_id(room_id):
        """Find a room by ID."""
        query = "SELECT * FROM rooms WHERE id = ?"
        result = execute_query(query, (room_id,), fetch_one=True)
        if result:
            return Room(
                id=result['id'],
                room_number=result['room_number'],
                room_type=result['room_type'],
                capacity=result['capacity'],
                price_per_night=result['price_per_night'],
                status=result['status'],
                description=result['description']
            )
        return None

    @staticmethod
    def find_all():
        """Find all rooms."""
        query = "SELECT * FROM rooms ORDER BY room_number"
        results = execute_query(query)
        rooms = []
        for row in results:
            rooms.append(Room(
                id=row['id'],
                room_number=row['room_number'],
                room_type=row['room_type'],
                capacity=row['capacity'],
                price_per_night=row['price_per_night'],
                status=row['status'],
                description=row['description']
            ))
        return rooms

    @staticmethod
    def find_by_status(status):
        """Find all rooms with a specific status."""
        query = "SELECT * FROM rooms WHERE status = ? ORDER BY room_number"
        results = execute_query(query, (status,))
        rooms = []
        for row in results:
            rooms.append(Room(
                id=row['id'],
                room_number=row['room_number'],
                room_type=row['room_type'],
                capacity=row['capacity'],
                price_per_night=row['price_per_night'],
                status=row['status'],
                description=row['description']
            ))
        return rooms

    def to_dict(self):
        """Convert room to dictionary."""
        return {
            'id': self.id,
            'room_number': self.room_number,
            'room_type': self.room_type,
            'capacity': self.capacity,
            'price_per_night': float(self.price_per_night),
            'status': self.status,
            'description': self.description
        }
