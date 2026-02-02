from backend.database.db import execute_query, execute_update, get_db_connection

class Guest:
    def __init__(self, first_name, last_name, email, phone, address=None, city=None, country=None, id=None):
        self.id = id
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.phone = phone
        self.address = address
        self.city = city
        self.country = country

    def save(self):
        """Save guest to database (insert or update)."""
        if self.id:
            # Update existing guest
            query = """
                UPDATE guests 
                SET first_name = ?, last_name = ?, email = ?, phone = ?, 
                    address = ?, city = ?, country = ?, updated_at = CURRENT_TIMESTAMP
                WHERE id = ?
            """
            execute_update(query, (self.first_name, self.last_name, self.email, self.phone,
                                 self.address, self.city, self.country, self.id))
            return self.id
        else:
            # Insert new guest
            query = """
                INSERT INTO guests (first_name, last_name, email, phone, address, city, country)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """
            self.id = execute_update(query, (self.first_name, self.last_name, self.email, self.phone,
                                            self.address, self.city, self.country))
            return self.id

    def delete(self):
        """Delete guest from database."""
        if self.id:
            query = "DELETE FROM guests WHERE id = ?"
            execute_update(query, (self.id,))
            return True
        return False

    @staticmethod
    def find_by_id(guest_id):
        """Find a guest by ID."""
        query = "SELECT * FROM guests WHERE id = ?"
        result = execute_query(query, (guest_id,), fetch_one=True)
        if result:
            return Guest(
                id=result['id'],
                first_name=result['first_name'],
                last_name=result['last_name'],
                email=result['email'],
                phone=result['phone'],
                address=result['address'],
                city=result['city'],
                country=result['country']
            )
        return None

    @staticmethod
    def find_all():
        """Find all guests."""
        query = "SELECT * FROM guests ORDER BY created_at DESC"
        results = execute_query(query)
        guests = []
        for row in results:
            guests.append(Guest(
                id=row['id'],
                first_name=row['first_name'],
                last_name=row['last_name'],
                email=row['email'],
                phone=row['phone'],
                address=row['address'],
                city=row['city'],
                country=row['country']
            ))
        return guests

    @staticmethod
    def find_by_email(email):
        """Find a guest by email."""
        query = "SELECT * FROM guests WHERE email = ?"
        result = execute_query(query, (email,), fetch_one=True)
        if result:
            return Guest(
                id=result['id'],
                first_name=result['first_name'],
                last_name=result['last_name'],
                email=result['email'],
                phone=result['phone'],
                address=result['address'],
                city=result['city'],
                country=result['country']
            )
        return None

    def to_dict(self):
        """Convert guest to dictionary."""
        return {
            'id': self.id,
            'first_name': self.first_name,
            'last_name': self.last_name,
            'email': self.email,
            'phone': self.phone,
            'address': self.address,
            'city': self.city,
            'country': self.country
        }
