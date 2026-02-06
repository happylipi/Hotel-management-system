import json
from flask import request

def extract_json(raw_body=None):
    """Parse JSON from Flask request or raw body and return dict.
    
    If raw_body is provided, parse it. Otherwise, get JSON from Flask request.
    This function is backwards-compatible.
    """
    # If raw_body is provided, use it
    if raw_body is not None:
        # If already dict-like, return
        if isinstance(raw_body, dict):
            return raw_body
        try:
            if isinstance(raw_body, bytes):
                raw_body = raw_body.decode('utf-8')
            return json.loads(raw_body) if raw_body else {}
        except Exception:
            return {}
    
    # Otherwise, get from Flask request
    try:
        return request.get_json(force=True, silent=True) or {}
    except Exception:
        return {}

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
