from flask import Flask, render_template, request
from flask_cors import CORS
from backend.database.db import initialize_database
from backend.controllers import guest_controller, room_controller
from backend.controllers import booking_cntroller
from backend.utils import request_parser

app = Flask(__name__, template_folder='frontend/pages', static_folder='frontend', static_url_path='')

# Enable CORS for all routes
CORS(app)

# Initialize database
initialize_database()

# ==================== GUEST ROUTES ====================
@app.route('/api/guests', methods=['POST'])
def create_guest():
    data = request_parser.extract_json()
    return guest_controller.create_guest(data)

@app.route('/api/guests', methods=['GET'])
def get_guests():
    return guest_controller.get_all_guests()

@app.route('/api/guests/<int:guest_id>', methods=['GET'])
def get_guest(guest_id):
    return guest_controller.get_guest(guest_id)

@app.route('/api/guests/<int:guest_id>', methods=['PUT'])
def update_guest(guest_id):
    data = request_parser.extract_json()
    return guest_controller.update_guest(guest_id, data)

@app.route('/api/guests/<int:guest_id>', methods=['DELETE'])
def delete_guest(guest_id):
    return guest_controller.delete_guest(guest_id)

# ==================== ROOM ROUTES ====================
@app.route('/api/rooms', methods=['POST'])
def create_room():
    data = request_parser.extract_json()
    return room_controller.create_room(data)

@app.route('/api/rooms', methods=['GET'])
def get_rooms():
    return room_controller.get_all_rooms()

@app.route('/api/rooms/<int:room_id>', methods=['GET'])
def get_room(room_id):
    return room_controller.get_room(room_id)

@app.route('/api/rooms/<int:room_id>', methods=['PUT'])
def update_room(room_id):
    data = request_parser.extract_json()
    return room_controller.update_room(room_id, data)

@app.route('/api/rooms/<int:room_id>', methods=['DELETE'])
def delete_room(room_id):
    return room_controller.delete_room(room_id)

@app.route('/api/rooms/status/<status>', methods=['GET'])
def get_rooms_by_status(status):
    return room_controller.get_rooms_by_status(status)

# ==================== BOOKING ROUTES ====================
@app.route('/api/bookings', methods=['POST'])
def create_booking():
    data = request_parser.extract_json()
    return booking_cntroller.create_booking(data)

@app.route('/api/bookings', methods=['GET'])
def get_bookings():
    return booking_cntroller.get_all_bookings()

@app.route('/api/bookings/<int:booking_id>', methods=['GET'])
def get_booking(booking_id):
    return booking_cntroller.get_booking(booking_id)

@app.route('/api/bookings/<int:booking_id>', methods=['PUT'])
def update_booking(booking_id):
    data = request_parser.extract_json()
    return booking_cntroller.update_booking(booking_id, data)

@app.route('/api/bookings/<int:booking_id>', methods=['DELETE'])
def delete_booking(booking_id):
    return booking_cntroller.delete_booking(booking_id)

@app.route('/api/bookings/guest/<int:guest_id>', methods=['GET'])
def get_bookings_by_guest(guest_id):
    return booking_cntroller.get_bookings_by_guest(guest_id)

@app.route('/api/bookings/room/<int:room_id>', methods=['GET'])
def get_bookings_by_room(room_id):
    return booking_cntroller.get_bookings_by_room(room_id)

# ==================== PAGE ROUTES ====================
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/guests')
def guests_page():
    return render_template('guests.html')

@app.route('/rooms')
def rooms_page():
    return render_template('rooms.html')

@app.route('/bookings')
def bookings_page():
    return render_template('bookings.html')

# ==================== ERROR HANDLERS ====================
@app.errorhandler(404)
def not_found(error):
    from backend.utils import response_builder
    return response_builder.not_found("API endpoint not found")

@app.errorhandler(500)
def internal_error(error):
    from backend.utils import response_builder
    return response_builder.internal_error("Internal server error")

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
