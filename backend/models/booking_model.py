from backend.database.db import execute_query, execute_update
from datetime import datetime
import sqlite3

class Booking:
    def __init__(self, guest_id, room_id, check_in_date, check_out_date, number_of_guests, 
                 total_price=None, status='pending', notes=None, id=None):
        self.id = id
        self.guest_id = guest_id
        self.room_id = room_id
        self.check_in_date = check_in_date
        self.check_out_date = check_out_date
        self.number_of_guests = number_of_guests
        self.total_price = total_price
        self.status = status
        self.notes = notes

    def save(self):
        """Save booking to database (insert or update)."""
        try:
            if self.id:
                # Update existing booking
                query = """
                    UPDATE bookings 
                    SET guest_id = ?, room_id = ?, check_in_date = ?, check_out_date = ?, 
                        number_of_guests = ?, total_price = ?, status = ?, notes = ?, updated_at = CURRENT_TIMESTAMP
                    WHERE id = ?
                """
                execute_update(query, (self.guest_id, self.room_id, self.check_in_date, self.check_out_date,
                                     self.number_of_guests, self.total_price, self.status, self.notes, self.id))
                return self.id
            else:
                # Insert new booking
                query = """
                    INSERT INTO bookings (guest_id, room_id, check_in_date, check_out_date, 
                                         number_of_guests, total_price, status, notes)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """
                self.id = execute_update(query, (self.guest_id, self.room_id, self.check_in_date, 
                                                self.check_out_date, self.number_of_guests, 
                                                self.total_price, self.status, self.notes))
                return self.id
        except sqlite3.IntegrityError as e:
            raise ValueError(f"Database constraint error: {str(e)}")
        except Exception as e:
            raise ValueError(f"Error saving booking: {str(e)}")

    def delete(self):
        """Delete booking from database."""
        if self.id:
            query = "DELETE FROM bookings WHERE id = ?"
            execute_update(query, (self.id,))
            return True
        return False

    @staticmethod
    def find_by_id(booking_id):
        """Find a booking by ID."""
        query = "SELECT * FROM bookings WHERE id = ?"
        result = execute_query(query, (booking_id,), fetch_one=True)
        if result:
            return Booking(
                id=result['id'],
                guest_id=result['guest_id'],
                room_id=result['room_id'],
                check_in_date=result['check_in_date'],
                check_out_date=result['check_out_date'],
                number_of_guests=result['number_of_guests'],
                total_price=result['total_price'],
                status=result['status'],
                notes=result['notes']
            )
        return None

    @staticmethod
    def find_all():
        """Find all bookings."""
        query = "SELECT * FROM bookings ORDER BY check_in_date DESC"
        results = execute_query(query)
        bookings = []
        for row in results:
            bookings.append(Booking(
                id=row['id'],
                guest_id=row['guest_id'],
                room_id=row['room_id'],
                check_in_date=row['check_in_date'],
                check_out_date=row['check_out_date'],
                number_of_guests=row['number_of_guests'],
                total_price=row['total_price'],
                status=row['status'],
                notes=row['notes']
            ))
        return bookings

    @staticmethod
    def find_by_guest(guest_id):
        """Find all bookings for a specific guest."""
        query = "SELECT * FROM bookings WHERE guest_id = ? ORDER BY check_in_date DESC"
        results = execute_query(query, (guest_id,))
        bookings = []
        for row in results:
            bookings.append(Booking(
                id=row['id'],
                guest_id=row['guest_id'],
                room_id=row['room_id'],
                check_in_date=row['check_in_date'],
                check_out_date=row['check_out_date'],
                number_of_guests=row['number_of_guests'],
                total_price=row['total_price'],
                status=row['status'],
                notes=row['notes']
            ))
        return bookings

    @staticmethod
    def find_by_room(room_id):
        """Find all bookings for a specific room."""
        query = "SELECT * FROM bookings WHERE room_id = ? ORDER BY check_in_date DESC"
        results = execute_query(query, (room_id,))
        bookings = []
        for row in results:
            bookings.append(Booking(
                id=row['id'],
                guest_id=row['guest_id'],
                room_id=row['room_id'],
                check_in_date=row['check_in_date'],
                check_out_date=row['check_out_date'],
                number_of_guests=row['number_of_guests'],
                total_price=row['total_price'],
                status=row['status'],
                notes=row['notes']
            ))
        return bookings

    def to_dict(self):
        """Convert booking to dictionary."""
        return {
            'id': self.id,
            'guest_id': self.guest_id,
            'room_id': self.room_id,
            'check_in_date': self.check_in_date,
            'check_out_date': self.check_out_date,
            'number_of_guests': self.number_of_guests,
            'total_price': float(self.total_price) if self.total_price else None,
            'status': self.status,
            'notes': self.notes
        }
