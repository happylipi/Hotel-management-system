from backend.models.booking_model import Booking
from backend.models.guest_model import Guest
from backend.models.room_model import Room
from backend.database.db import check_room_availability
from backend.utils.request_parser import extract_json, validate_required_fields
from backend.utils import response_builder
from datetime import datetime

def create_booking(request_data):
    """Create a new booking."""
    required_fields = ['guest_id', 'room_id', 'check_in_date', 'check_out_date', 'number_of_guests']
    is_valid, error_msg = validate_required_fields(request_data, required_fields)
    
    if not is_valid:
        return response_builder.bad_request(error_msg)
    
    # Validate guest exists
    guest = Guest.find_by_id(request_data['guest_id'])
    if not guest:
        return response_builder.bad_request(f"Guest with ID {request_data['guest_id']} not found")
    
    # Validate room exists
    room = Room.find_by_id(request_data['room_id'])
    if not room:
        return response_builder.bad_request(f"Room with ID {request_data['room_id']} not found")
    
    # Validate dates
    try:
        check_in = request_data['check_in_date']
        check_out = request_data['check_out_date']
        
        # Try to parse dates if they're strings
        if isinstance(check_in, str):
            check_in = datetime.strptime(check_in, '%Y-%m-%d').date()
        if isinstance(check_out, str):
            check_out = datetime.strptime(check_out, '%Y-%m-%d').date()
        
        if check_out <= check_in:
            return response_builder.bad_request("Check-out date must be after check-in date")
    except ValueError:
        return response_builder.bad_request("Invalid date format. Use YYYY-MM-DD")
    
    # Validate number of guests
    try:
        num_guests = int(request_data['number_of_guests'])
        if num_guests <= 0:
            return response_builder.bad_request("Number of guests must be greater than 0")
        if num_guests > room.capacity:
            return response_builder.bad_request(f"Room capacity is {room.capacity}, cannot accommodate {num_guests} guests")
    except ValueError:
        return response_builder.bad_request("Number of guests must be numeric")
    
    # Check room availability
    if not check_room_availability(request_data['room_id'], str(check_in), str(check_out)):
        return response_builder.bad_request("Room is not available for the selected dates")
    
    # Calculate total price
    delta = check_out - check_in
    total_price = room.price_per_night * delta.days
    
    try:
        booking = Booking(
            guest_id=request_data['guest_id'],
            room_id=request_data['room_id'],
            check_in_date=str(check_in),
            check_out_date=str(check_out),
            number_of_guests=num_guests,
            total_price=total_price,
            status=request_data.get('status', 'pending'),
            notes=request_data.get('notes')
        )
        
        booking.save()
        return response_builder.created(booking.to_dict(), "Booking created successfully")
    except ValueError as e:
        return response_builder.bad_request(str(e))
    except Exception as e:
        return response_builder.internal_error(f"Error creating booking: {str(e)}")

def get_booking(booking_id):
    """Get a booking by ID."""
    booking = Booking.find_by_id(booking_id)
    if not booking:
        return response_builder.not_found(f"Booking with ID {booking_id} not found")
    return response_builder.success(booking.to_dict())

def get_all_bookings():
    """Get all bookings."""
    bookings = Booking.find_all()
    bookings_data = [booking.to_dict() for booking in bookings]
    return response_builder.success(bookings_data)

def get_bookings_by_guest(guest_id):
    """Get all bookings for a specific guest."""
    guest = Guest.find_by_id(guest_id)
    if not guest:
        return response_builder.not_found(f"Guest with ID {guest_id} not found")
    
    bookings = Booking.find_by_guest(guest_id)
    bookings_data = [booking.to_dict() for booking in bookings]
    return response_builder.success(bookings_data)

def get_bookings_by_room(room_id):
    """Get all bookings for a specific room."""
    room = Room.find_by_id(room_id)
    if not room:
        return response_builder.not_found(f"Room with ID {room_id} not found")
    
    bookings = Booking.find_by_room(room_id)
    bookings_data = [booking.to_dict() for booking in bookings]
    return response_builder.success(bookings_data)

def update_booking(booking_id, request_data):
    """Update a booking."""
    booking = Booking.find_by_id(booking_id)
    if not booking:
        return response_builder.not_found(f"Booking with ID {booking_id} not found")
    
    # Validate if guest or dates are being changed
    if 'guest_id' in request_data and request_data['guest_id'] != booking.guest_id:
        guest = Guest.find_by_id(request_data['guest_id'])
        if not guest:
            return response_builder.bad_request(f"Guest with ID {request_data['guest_id']} not found")
        booking.guest_id = request_data['guest_id']
    
    if 'room_id' in request_data and request_data['room_id'] != booking.room_id:
        room = Room.find_by_id(request_data['room_id'])
        if not room:
            return response_builder.bad_request(f"Room with ID {request_data['room_id']} not found")
        booking.room_id = request_data['room_id']
    
    # Handle date updates
    check_in = booking.check_in_date
    check_out = booking.check_out_date
    
    if 'check_in_date' in request_data:
        check_in = request_data['check_in_date']
    if 'check_out_date' in request_data:
        check_out = request_data['check_out_date']
    
    # Validate dates if changed
    if 'check_in_date' in request_data or 'check_out_date' in request_data:
        try:
            if isinstance(check_in, str):
                check_in = datetime.strptime(check_in, '%Y-%m-%d').date()
            if isinstance(check_out, str):
                check_out = datetime.strptime(check_out, '%Y-%m-%d').date()
            
            if check_out <= check_in:
                return response_builder.bad_request("Check-out date must be after check-in date")
            
            # Check availability with exclusion of current booking
            if not check_room_availability(booking.room_id, str(check_in), str(check_out), booking.id):
                return response_builder.bad_request("Room is not available for the selected dates")
            
            booking.check_in_date = str(check_in)
            booking.check_out_date = str(check_out)
        except ValueError:
            return response_builder.bad_request("Invalid date format. Use YYYY-MM-DD")
    
    if 'number_of_guests' in request_data:
        try:
            num_guests = int(request_data['number_of_guests'])
            room = Room.find_by_id(booking.room_id)
            if num_guests > room.capacity:
                return response_builder.bad_request(f"Room capacity is {room.capacity}")
            booking.number_of_guests = num_guests
        except ValueError:
            return response_builder.bad_request("Number of guests must be numeric")
    
    if 'status' in request_data:
        booking.status = request_data['status']
    if 'notes' in request_data:
        booking.notes = request_data['notes']
    
    # Recalculate total price
    room = Room.find_by_id(booking.room_id)
    check_in_date = datetime.strptime(booking.check_in_date, '%Y-%m-%d').date() if isinstance(booking.check_in_date, str) else booking.check_in_date
    check_out_date = datetime.strptime(booking.check_out_date, '%Y-%m-%d').date() if isinstance(booking.check_out_date, str) else booking.check_out_date
    delta = check_out_date - check_in_date
    booking.total_price = room.price_per_night * delta.days
    
    booking.save()
    return response_builder.success(booking.to_dict(), "Booking updated successfully")

def delete_booking(booking_id):
    """Delete a booking."""
    booking = Booking.find_by_id(booking_id)
    if not booking:
        return response_builder.not_found(f"Booking with ID {booking_id} not found")
    
    booking.delete()
    return response_builder.success(None, "Booking deleted successfully")
