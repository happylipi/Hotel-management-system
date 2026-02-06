# Frontend Setup - Hotel Management System

## Frontend Structure

The frontend is fully integrated into the Flask application and serves automatically when you run `python app.py`.

### Directory Structure

```
frontend/
├── index.html                 # Dashboard home page
├── css/
│   └── style.css             # Comprehensive styling
├── js/
│   ├── common.js             # Shared utilities & API functions
│   ├── dashboard.js          # Dashboard page logic
│   ├── guests.js             # Guest management logic
│   ├── rooms.js              # Room management logic
│   └── booking.js            # Booking management logic
└── pages/
    ├── guests.html           # Guest management page
    ├── rooms.html            # Room management page
    └── bookings.html         # Booking management page
```

## Features

### Dashboard (`/`)
- Real-time statistics (guests, rooms, bookings)
- Occupancy rate calculation
- Recent bookings overview
- Quick access to management pages

### Guest Management (`/pages/guests.html`)
- Add new guests
- Edit guest information
- Delete guests
- View all guests in table format
- Modal forms for data entry

### Room Management (`/pages/rooms.html`)
- Add new rooms
- Edit room details (number, type, price)
- Mark rooms as available/unavailable
- Delete rooms
- Display room availability status

### Booking Management (`/pages/bookings.html`)
- Create new bookings
- Select guest and room from dropdowns
- Set check-in and check-out dates
- Track booking status (pending, confirmed, cancelled)
- Edit existing bookings
- Delete bookings
- Automatic guest and room data population

## Running the Application

### Start the Server

```bash
# Navigate to project root
cd /workspaces/Hotel-management-system

# Run the application
python app.py
```

The server will start on `http://localhost:5000` and serve:
- **Dashboard**: `http://localhost:5000`
- **Guests**: `http://localhost:5000/pages/guests.html`
- **Rooms**: `http://localhost:5000/pages/rooms.html`
- **Bookings**: `http://localhost:5000/pages/bookings.html`

### API Endpoints

All endpoints are JSON-based:

#### Guests
- `GET /api/guests` - Get all guests
- `GET /api/guests/<id>` - Get specific guest
- `POST /api/guests` - Create guest
- `PUT /api/guests/<id>` - Update guest
- `DELETE /api/guests/<id>` - Delete guest

#### Rooms
- `GET /api/rooms` - Get all rooms
- `GET /api/rooms/<id>` - Get specific room
- `POST /api/rooms` - Create room
- `PUT /api/rooms/<id>` - Update room
- `DELETE /api/rooms/<id>` - Delete room

#### Bookings
- `GET /api/bookings` - Get all bookings
- `GET /api/bookings/<id>` - Get specific booking
- `POST /api/bookings` - Create booking
- `PUT /api/bookings/<id>` - Update booking
- `DELETE /api/bookings/<id>` - Delete booking

#### Health Check
- `GET /api/health` - Server status

## API Request/Response Format

### Creating a Guest
```bash
curl -X POST http://localhost:5000/api/guests \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "555-1234"
  }'
```

### Creating a Room
```bash
curl -X POST http://localhost:5000/api/rooms \
  -H "Content-Type: application/json" \
  -d '{
    "room_number": "101",
    "room_type": "Double",
    "price": 150.00,
    "available": true
  }'
```

### Creating a Booking
```bash
curl -X POST http://localhost:5000/api/bookings \
  -H "Content-Type: application/json" \
  -d '{
    "guest_id": 1,
    "room_id": 1,
    "check_in": "2026-02-10",
    "check_out": "2026-02-15",
    "status": "confirmed"
  }'
```

## Testing with test_commands.sh

A comprehensive test script is included:

```bash
chmod +x test_commands.sh
./test_commands.sh
```

This displays all available API commands that can be copy-pasted to test the system.

## Frontend Technologies

- **HTML5** - Semantic markup
- **CSS3** - Modern styling with CSS variables and Grid/Flexbox
- **Vanilla JavaScript** - No frameworks, lightweight and fast
- **Fetch API** - For API communication

## Features in Detail

### Modal Forms
- Add/Edit forms appear in modal dialogs
- Prevents page navigation during form entry
- Beautiful overlay with clean design

### Real-time Validation
- Email validation
- Date range validation (check-out after check-in)
- Required field validation
- User-friendly error messages

### Notifications
- Success notifications (green)
- Error notifications (red)
- Auto-dismiss after 3 seconds
- Bottom-right positioning

### Responsive Design
- Mobile-friendly layout
- Tablet support
- Desktop optimization
- Flexible grid system

### Data Management
- Real-time data loading from API
- Proper error handling
- Loading states
- Empty state messages

## Development Notes

### Adding New Features

1. **Update backend** - Add API endpoints in controllers
2. **Update frontend** - Add HTML, CSS, and JavaScript
3. **Test API** - Use curl or the test_commands.sh script
4. **Test UI** - Verify in browser

### Common Tasks

**To add a new management page:**
1. Create HTML file in `frontend/pages/`
2. Create JavaScript file in `frontend/js/`
3. Add navigation link in navbar
4. Implement CRUD functions

**To add API error handling:**
- Check `frontend/js/common.js` for `apiRequest()` function
- Modify error handling as needed

## Troubleshooting

### Port 5000 already in use
```bash
pkill -f "python app.py"
```

### Frontend not loading
- Check browser console (F12) for errors
- Verify files exist in `frontend/` directory
- Restart the server

### API calls failing
- Check if backend server is running
- Verify endpoint URLs in API calls
- Check browser console for network errors

### Database not initializing
- Check `backend/database/schema.sql` exists
- Verify database file path
- Check file permissions

## Browser Compatibility

- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

## Performance

- No external dependencies
- Lightweight CSS (~20KB)
- Minimal JavaScript bundles
- Fast API responses
- Efficient DOM updates
