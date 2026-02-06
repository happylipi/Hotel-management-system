from backend.models.room_model import Room
from backend.utils.request_parser import extract_json, validate_required_fields
from backend.utils import response_builder

def create_room(request_data):
    """Create a new room."""
    required_fields = ['room_number', 'room_type', 'capacity', 'price_per_night']
    is_valid, error_msg = validate_required_fields(request_data, required_fields)
    
    if not is_valid:
        return response_builder.bad_request(error_msg)
    
    # Validate numeric fields
    try:
        capacity = int(request_data['capacity'])
        price = float(request_data['price_per_night'])
        
        if capacity <= 0:
            return response_builder.bad_request("Capacity must be greater than 0")
        if price <= 0:
            return response_builder.bad_request("Price must be greater than 0")
    except ValueError:
        return response_builder.bad_request("Capacity and price must be numeric values")
    
    try:
        room = Room(
            room_number=str(request_data['room_number']),
            room_type=request_data['room_type'],
            capacity=capacity,
            price_per_night=price,
            status=request_data.get('status', 'available'),
            description=request_data.get('description')
        )
        
        room.save()
        return response_builder.created(room.to_dict(), "Room created successfully")
    except ValueError as e:
        return response_builder.bad_request(str(e))
    except Exception as e:
        return response_builder.internal_error(f"Error creating room: {str(e)}")

def get_room(room_id):
    """Get a room by ID."""
    room = Room.find_by_id(room_id)
    if not room:
        return response_builder.not_found(f"Room with ID {room_id} not found")
    return response_builder.success(room.to_dict())

def get_all_rooms():
    """Get all rooms."""
    rooms = Room.find_all()
    rooms_data = [room.to_dict() for room in rooms]
    return response_builder.success(rooms_data)

def get_rooms_by_status(status):
    """Get all rooms with a specific status."""
    rooms = Room.find_by_status(status)
    rooms_data = [room.to_dict() for room in rooms]
    return response_builder.success(rooms_data)

def update_room(room_id, request_data):
    """Update a room."""
    room = Room.find_by_id(room_id)
    if not room:
        return response_builder.not_found(f"Room with ID {room_id} not found")
    
    # Update fields
    if 'room_number' in request_data:
        room.room_number = str(request_data['room_number'])
    if 'room_type' in request_data:
        room.room_type = request_data['room_type']
    if 'capacity' in request_data:
        try:
            capacity = int(request_data['capacity'])
            if capacity <= 0:
                return response_builder.bad_request("Capacity must be greater than 0")
            room.capacity = capacity
        except ValueError:
            return response_builder.bad_request("Capacity must be numeric")
    if 'price_per_night' in request_data:
        try:
            price = float(request_data['price_per_night'])
            if price <= 0:
                return response_builder.bad_request("Price must be greater than 0")
            room.price_per_night = price
        except ValueError:
            return response_builder.bad_request("Price must be numeric")
    if 'status' in request_data:
        room.status = request_data['status']
    if 'description' in request_data:
        room.description = request_data['description']
    
    room.save()
    return response_builder.success(room.to_dict(), "Room updated successfully")

def delete_room(room_id):
    """Delete a room."""
    room = Room.find_by_id(room_id)
    if not room:
        return response_builder.not_found(f"Room with ID {room_id} not found")
    
    room.delete()
    return response_builder.success(None, "Room deleted successfully")
