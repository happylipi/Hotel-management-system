#!/usr/bin/env python3
import sys
sys.path.insert(0, '/workspaces/Hotel-management-system/backend')

from database.db import initialize_database
from controllers.room_controller import create_room

# Initialize database
initialize_database()

# Test creating a room
test_data = {
    'room_number': '101',
    'room_type': 'Single',
    'capacity': 1,
    'price_per_night': 100.0,
    'status': 'available'
}

result = create_room(test_data)
print("Result:", result)
print("Status code:", result[1] if isinstance(result, tuple) else "N/A")
