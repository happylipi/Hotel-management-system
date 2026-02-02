from flask import jsonify

def success(data=None, message="Success", status_code=200):
    """Build a successful response."""
    response = {
        "status": "success",
        "message": message,
        "data": data
    }
    return jsonify(response), status_code

def error(message="Error", status_code=400, data=None):
    """Build an error response."""
    response = {
        "status": "error",
        "message": message,
        "data": data
    }
    return jsonify(response), status_code

def created(data, message="Resource created successfully"):
    """Build a 201 created response."""
    return success(data, message, 201)

def not_found(message="Resource not found"):
    """Build a 404 not found response."""
    return error(message, 404)

def bad_request(message="Bad request"):
    """Build a 400 bad request response."""
    return error(message, 400)

def internal_error(message="Internal server error"):
    """Build a 500 internal server error response."""
    return error(message, 500)
