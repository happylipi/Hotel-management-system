from flask import Blueprint, request, jsonify
from backend.utils.request_parser import extract_json
from backend.controllers.guest_controller import (
    create_guest, get_guest, get_all_guests, update_guest, delete_guest
)
from backend.controllers.room_controller import (
    create_room, get_room, get_all_rooms, update_room, delete_room
)
from backend.controllers.booking_controller import (
    create_booking, get_booking, get_all_bookings, update_booking, delete_booking
)

# Create blueprints for each entity
guests_bp = Blueprint('guests', __name__, url_prefix='/api/guests')
rooms_bp = Blueprint('rooms', __name__, url_prefix='/api/rooms')
bookings_bp = Blueprint('bookings', __name__, url_prefix='/api/bookings')

# ==================== GUEST ROUTES ====================
@guests_bp.route('', methods=['POST'])
def handle_create_guest():
    """Create a new guest"""
    request_data = extract_json()
    return create_guest(request_data)

@guests_bp.route('', methods=['GET'])
def handle_get_all_guests():
    """Get all guests"""
    return get_all_guests()

@guests_bp.route('/<int:guest_id>', methods=['GET'])
def handle_get_guest(guest_id):
    """Get a specific guest by ID"""
    return get_guest(guest_id)

@guests_bp.route('/<int:guest_id>', methods=['PUT'])
def handle_update_guest(guest_id):
    """Update a guest"""
    request_data = extract_json()
    return update_guest(guest_id, request_data)

@guests_bp.route('/<int:guest_id>', methods=['DELETE'])
def handle_delete_guest(guest_id):
    """Delete a guest"""
    return delete_guest(guest_id)

# ==================== ROOM ROUTES ====================
@rooms_bp.route('', methods=['POST'])
def handle_create_room():
    """Create a new room"""
    request_data = extract_json()
    return create_room(request_data)

@rooms_bp.route('', methods=['GET'])
def handle_get_all_rooms():
    """Get all rooms"""
    return get_all_rooms()

@rooms_bp.route('/<int:room_id>', methods=['GET'])
def handle_get_room(room_id):
    """Get a specific room by ID"""
    return get_room(room_id)

@rooms_bp.route('/<int:room_id>', methods=['PUT'])
def handle_update_room(room_id):
    """Update a room"""
    request_data = extract_json()
    return update_room(room_id, request_data)

@rooms_bp.route('/<int:room_id>', methods=['DELETE'])
def handle_delete_room(room_id):
    """Delete a room"""
    return delete_room(room_id)

# ==================== BOOKING ROUTES ====================
@bookings_bp.route('', methods=['POST'])
def handle_create_booking():
    """Create a new booking"""
    request_data = extract_json()
    return create_booking(request_data)

@bookings_bp.route('', methods=['GET'])
def handle_get_all_bookings():
    """Get all bookings"""
    return get_all_bookings()

@bookings_bp.route('/<int:booking_id>', methods=['GET'])
def handle_get_booking(booking_id):
    """Get a specific booking by ID"""
    return get_booking(booking_id)

@bookings_bp.route('/<int:booking_id>', methods=['PUT'])
def handle_update_booking(booking_id):
    """Update a booking"""
    request_data = extract_json()
    return update_booking(booking_id, request_data)

@bookings_bp.route('/<int:booking_id>', methods=['DELETE'])
def handle_delete_booking(booking_id):
    """Delete a booking"""
    return delete_booking(booking_id)

# ==================== REGISTER BLUEPRINTS ====================
def register_routes(app):
    """Register all blueprints with the Flask app"""
    app.register_blueprint(guests_bp)
    app.register_blueprint(rooms_bp)
    app.register_blueprint(bookings_bp)
