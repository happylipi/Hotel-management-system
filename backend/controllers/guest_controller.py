from backend.models.guest_model import Guest
from backend.utils.request_parser import extract_json, validate_required_fields, validate_email, validate_phone
from backend.utils import response_builder

def create_guest(request_data):
    """Create a new guest."""
    required_fields = ['first_name', 'last_name', 'email', 'phone']
    is_valid, error_msg = validate_required_fields(request_data, required_fields)
    
    if not is_valid:
        return response_builder.bad_request(error_msg)
    
    # Validate email format
    if not validate_email(request_data['email']):
        return response_builder.bad_request("Invalid email format")
    
    # Validate phone format
    if not validate_phone(request_data['phone']):
        return response_builder.bad_request("Invalid phone format")
    
    # Check if email already exists
    existing_guest = Guest.find_by_email(request_data['email'])
    if existing_guest:
        return response_builder.bad_request("Email already exists")
    
    guest = Guest(
        first_name=request_data['first_name'],
        last_name=request_data['last_name'],
        email=request_data['email'],
        phone=request_data['phone'],
        address=request_data.get('address'),
        city=request_data.get('city'),
        country=request_data.get('country')
    )
    
    guest_id = guest.save()
    return response_builder.created(guest.to_dict(), "Guest created successfully")

def get_guest(guest_id):
    """Get a guest by ID."""
    guest = Guest.find_by_id(guest_id)
    if not guest:
        return response_builder.not_found(f"Guest with ID {guest_id} not found")
    return response_builder.success(guest.to_dict())

def get_all_guests():
    """Get all guests."""
    guests = Guest.find_all()
    guests_data = [guest.to_dict() for guest in guests]
    return response_builder.success(guests_data)

def update_guest(guest_id, request_data):
    """Update a guest."""
    guest = Guest.find_by_id(guest_id)
    if not guest:
        return response_builder.not_found(f"Guest with ID {guest_id} not found")
    
    # Update fields
    if 'first_name' in request_data:
        guest.first_name = request_data['first_name']
    if 'last_name' in request_data:
        guest.last_name = request_data['last_name']
    if 'email' in request_data:
        if request_data['email'] != guest.email:
            # Check if new email already exists
            existing_guest = Guest.find_by_email(request_data['email'])
            if existing_guest:
                return response_builder.bad_request("Email already exists")
            if not validate_email(request_data['email']):
                return response_builder.bad_request("Invalid email format")
        guest.email = request_data['email']
    if 'phone' in request_data:
        if not validate_phone(request_data['phone']):
            return response_builder.bad_request("Invalid phone format")
        guest.phone = request_data['phone']
    if 'address' in request_data:
        guest.address = request_data['address']
    if 'city' in request_data:
        guest.city = request_data['city']
    if 'country' in request_data:
        guest.country = request_data['country']
    
    guest.save()
    return response_builder.success(guest.to_dict(), "Guest updated successfully")

def delete_guest(guest_id):
    """Delete a guest."""
    guest = Guest.find_by_id(guest_id)
    if not guest:
        return response_builder.not_found(f"Guest with ID {guest_id} not found")
    
    guest.delete()
    return response_builder.success(None, "Guest deleted successfully")
