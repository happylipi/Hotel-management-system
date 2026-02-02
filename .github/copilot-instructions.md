# Copilot Instructions for Hotel Management System

## Project Overview
A full-stack hotel management system with a Flask/Python backend and vanilla JavaScript frontend. The project manages three core entities: **Guests**, **Rooms**, and **Bookings**.

## Architecture

### Backend Structure (`backend/`)
- **Controllers** (`controllers/`): Request handlers for each entity
  - `booking_cntroller.py` (note: typo in filename, keep as-is for consistency)
  - `guest_controller.py`
  - `room_controller.py`
- **Models** (`models/`): Data models representing database entities
  - `booking_model.py`
  - `guest_model.py`
  - `room_model.py`
- **Database** (`database/db.py`): Database connection and initialization
- **Utils** (`utils/`): Shared utilities
  - `request_parser.py`: Parse incoming HTTP requests
  - `response_builder.py`: Format consistent API responses

### Frontend Structure (`frontend/`)
- **Pages** (`pages/`): Multi-page HTML views
  - `index.html`, `bookings.html`, `guests.html`, `rooms.html`
- **Scripts** (`js/`): Page-specific logic
  - `booking.js`, `guests.js`, `rooms.js`
- **Styles** (`css/style.css`): Centralized styling

### Database (`database/`)
- `schema.sql`: Database schema definition for SQLite/MySQL

## Key Patterns

### Controller Pattern
Each controller handles CRUD operations for its entity. Follow this structure:
```python
# backend/controllers/[entity]_controller.py
def create_[entity](request_data):
    # Validate, persist, return response

def get_[entity](id):
    # Fetch and return

def update_[entity](id, request_data):
    # Update and return

def delete_[entity](id):
    # Delete and return confirmation
```

### Model-View-Controller Flow
1. Frontend (`js/`) sends request to API endpoint
2. Backend controller receives and parses via `request_parser.py`
3. Controller delegates to model for business logic
4. Model interacts with database via `db.py`
5. Response formatted via `response_builder.py` and returned to frontend

### Request/Response Convention
- Use `request_parser.extract_json()` for parsing incoming data
- Use `response_builder.success(data)` and `response_builder.error(message)` for consistent API responses
- HTTP methods: GET (retrieve), POST (create), PUT (update), DELETE (remove)

## Entity Relationships
- **Guests**: Customers making bookings
- **Rooms**: Hotel inventory with pricing and availability
- **Bookings**: Links guests to rooms with check-in/check-out dates

Booking constraints:
- A booking requires a valid guest ID and room ID
- Check-out date must be after check-in date
- A room cannot have overlapping bookings
- Track booking status (pending, confirmed, cancelled)

## Development Workflow

### Adding a Feature
1. Update database schema in `database/schema.sql`
2. Define data model in `backend/models/[entity]_model.py`
3. Implement controller methods in `backend/controllers/[entity]_controller.py`
4. Create/update frontend page in `frontend/pages/[entity].html`
5. Add client-side logic in `frontend/js/[entity].js`

### Database Integration
- Models in `backend/models/` should include methods like `save()`, `delete()`, `find_by_id(id)`, `find_all()`
- Always validate input in models before database operations
- Use parameterized queries to prevent SQL injection

### Frontend Communication
- Fetch data from backend API endpoints (e.g., `/api/guests`, `/api/bookings`)
- Handle both success and error responses
- Update DOM dynamically without full page reloads where possible

## Important Notes
- Maintain naming consistency: controller filename `booking_cntroller.py` has a typo but keep it
- The entry point is `app.py` at project root (currently empty, to be implemented)
- Backend server runs from `backend/server.py`
- All API responses should be JSON format
- Frontend is vanilla JavaScript (no frameworks) - keep it lightweight
