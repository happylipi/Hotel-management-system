import json
from flask import request

def extract_json():
    """Extract and parse JSON from request body."""
    try:
        data = request.get_json()
        return data if data else {}
    except Exception as e:
        return {}

def get_request_data():
    """Get request data from JSON or form data."""
    if request.is_json:
        return extract_json()
    else:
        return request.form.to_dict()

def validate_required_fields(data, required_fields):
    """Validate that all required fields are present in data."""
    missing_fields = [field for field in required_fields if field not in data or data[field] is None]
    if missing_fields:
        return False, f"Missing required fields: {', '.join(missing_fields)}"
    return True, None

def validate_email(email):
    """Simple email validation."""
    import re
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_phone(phone):
    """Validate phone number format (basic)."""
    import re
    pattern = r'^\d{7,15}$'
    return re.match(pattern, phone.replace('-', '').replace(' ', '')) is not None
