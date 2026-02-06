import json

def _build(status: str, message: str, data, status_code: int):
    return ({
        "status": status,
        "message": message,
        "data": data
    }, status_code)

def success(data=None, message="Success", status_code=200):
    """Return a serializable success payload and HTTP status code."""
    return _build("success", message, data, status_code)

def error(message="Error", status_code=400, data=None):
    """Return a serializable error payload and HTTP status code."""
    return _build("error", message, data, status_code)

def created(data, message="Resource created successfully"):
    return success(data, message, 201)

def not_found(message="Resource not found"):
    return error(message, 404)

def bad_request(message="Bad request"):
    return error(message, 400)

def internal_error(message="Internal server error"):
    return error(message, 500)

def to_json_bytes(payload):
    """Helper to convert payload dict to JSON bytes."""
    return json.dumps(payload, default=str).encode('utf-8')
