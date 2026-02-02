// API URLs
const API_BASE = '/api';
const BOOKINGS_URL = `${API_BASE}/bookings`;
const GUESTS_URL = `${API_BASE}/guests`;
const ROOMS_URL = `${API_BASE}/rooms`;

// DOM Elements
const bookingForm = document.getElementById('booking-form');
const messageDiv = document.getElementById('message');
const bookingsTbody = document.getElementById('bookings-tbody');
const guestSelect = document.getElementById('guest-id');
const roomSelect = document.getElementById('room-id');

// Cache for data
let guestsCache = [];
let roomsCache = [];

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    loadGuests();
    loadRooms();
    loadBookings();
    bookingForm.addEventListener('submit', handleAddBooking);
});

// Load all guests
async function loadGuests() {
    try {
        const response = await fetch(GUESTS_URL);
        const data = await response.json();
        
        if (data.status === 'success') {
            guestsCache = data.data || [];
            populateGuestSelect();
        }
    } catch (error) {
        console.error('Error loading guests:', error);
    }
}

// Load all rooms
async function loadRooms() {
    try {
        const response = await fetch(ROOMS_URL);
        const data = await response.json();
        
        if (data.status === 'success') {
            roomsCache = data.data || [];
            populateRoomSelect();
        }
    } catch (error) {
        console.error('Error loading rooms:', error);
    }
}

// Populate guest select
function populateGuestSelect() {
    guestSelect.innerHTML = '<option value="">Select Guest</option>';
    guestsCache.forEach(guest => {
        const option = document.createElement('option');
        option.value = guest.id;
        option.textContent = `${guest.first_name} ${guest.last_name} (${guest.email})`;
        guestSelect.appendChild(option);
    });
}

// Populate room select
function populateRoomSelect() {
    roomSelect.innerHTML = '<option value="">Select Room</option>';
    roomsCache.forEach(room => {
        const option = document.createElement('option');
        option.value = room.id;
        option.textContent = `Room ${room.room_number} - ${room.room_type} ($${parseFloat(room.price_per_night).toFixed(2)}/night)`;
        roomSelect.appendChild(option);
    });
}

// Load all bookings
async function loadBookings() {
    try {
        const response = await fetch(BOOKINGS_URL);
        const data = await response.json();
        
        if (data.status === 'success') {
            displayBookings(data.data || []);
        } else {
            showMessage('Error loading bookings', 'error');
        }
    } catch (error) {
        console.error('Error:', error);
        showMessage('Error loading bookings', 'error');
    }
}

// Get guest name by ID
function getGuestName(guestId) {
    const guest = guestsCache.find(g => g.id === guestId);
    return guest ? `${guest.first_name} ${guest.last_name}` : 'Unknown';
}

// Get room number by ID
function getRoomNumber(roomId) {
    const room = roomsCache.find(r => r.id === roomId);
    return room ? room.room_number : 'Unknown';
}

// Display bookings in table
function displayBookings(bookings) {
    bookingsTbody.innerHTML = '';
    
    if (bookings.length === 0) {
        bookingsTbody.innerHTML = '<tr><td colspan="9" style="text-align: center; padding: 2rem;">No bookings found</td></tr>';
        return;
    }
    
    bookings.forEach(booking => {
        const statusClass = `status-${booking.status}`;
        const row = document.createElement('tr');
        row.innerHTML = `
            <td>${booking.id}</td>
            <td>${getGuestName(booking.guest_id)}</td>
            <td>${getRoomNumber(booking.room_id)}</td>
            <td>${booking.check_in_date}</td>
            <td>${booking.check_out_date}</td>
            <td>${booking.number_of_guests}</td>
            <td>$${parseFloat(booking.total_price).toFixed(2)}</td>
            <td><span class="status-badge ${statusClass}">${booking.status}</span></td>
            <td>
                <button class="btn btn-edit" onclick="editBooking(${booking.id})">Edit</button>
                <button class="btn btn-danger" onclick="deleteBooking(${booking.id})">Delete</button>
            </td>
        `;
        bookingsTbody.appendChild(row);
    });
}

// Handle add booking
async function handleAddBooking(e) {
    e.preventDefault();
    
    const bookingData = {
        guest_id: parseInt(document.getElementById('guest-id').value),
        room_id: parseInt(document.getElementById('room-id').value),
        check_in_date: document.getElementById('check-in-date').value,
        check_out_date: document.getElementById('check-out-date').value,
        number_of_guests: parseInt(document.getElementById('number-of-guests').value),
        status: document.getElementById('status').value,
        notes: document.getElementById('notes').value
    };
    
    if (!bookingData.guest_id) {
        showMessage('Please select a guest', 'error');
        return;
    }
    
    if (!bookingData.room_id) {
        showMessage('Please select a room', 'error');
        return;
    }
    
    try {
        const response = await fetch(BOOKINGS_URL, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(bookingData)
        });
        
        const data = await response.json();
        
        if (data.status === 'success') {
            showMessage('Booking created successfully!', 'success');
            bookingForm.reset();
            loadBookings();
        } else {
            showMessage(data.message || 'Error creating booking', 'error');
        }
    } catch (error) {
        console.error('Error:', error);
        showMessage('Error creating booking', 'error');
    }
}

// Edit booking
async function editBooking(id) {
    try {
        const response = await fetch(`${BOOKINGS_URL}/${id}`);
        const data = await response.json();
        
        if (data.status === 'success') {
            const booking = data.data;
            document.getElementById('guest-id').value = booking.guest_id;
            document.getElementById('room-id').value = booking.room_id;
            document.getElementById('check-in-date').value = booking.check_in_date;
            document.getElementById('check-out-date').value = booking.check_out_date;
            document.getElementById('number-of-guests').value = booking.number_of_guests;
            document.getElementById('status').value = booking.status;
            document.getElementById('notes').value = booking.notes || '';
            
            // Change form submit to update
            bookingForm.onsubmit = async (e) => {
                e.preventDefault();
                await updateBooking(id);
            };
            
            // Change button text
            const submitBtn = bookingForm.querySelector('button[type="submit"]');
            submitBtn.textContent = 'Update Booking';
            
            window.scrollTo(0, 0);
        }
    } catch (error) {
        console.error('Error:', error);
        showMessage('Error loading booking details', 'error');
    }
}

// Update booking
async function updateBooking(id) {
    const bookingData = {
        guest_id: parseInt(document.getElementById('guest-id').value),
        room_id: parseInt(document.getElementById('room-id').value),
        check_in_date: document.getElementById('check-in-date').value,
        check_out_date: document.getElementById('check-out-date').value,
        number_of_guests: parseInt(document.getElementById('number-of-guests').value),
        status: document.getElementById('status').value,
        notes: document.getElementById('notes').value
    };
    
    try {
        const response = await fetch(`${BOOKINGS_URL}/${id}`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(bookingData)
        });
        
        const data = await response.json();
        
        if (data.status === 'success') {
            showMessage('Booking updated successfully!', 'success');
            bookingForm.reset();
            bookingForm.onsubmit = handleAddBooking;
            document.querySelector('button[type="submit"]').textContent = 'Create Booking';
            loadBookings();
        } else {
            showMessage(data.message || 'Error updating booking', 'error');
        }
    } catch (error) {
        console.error('Error:', error);
        showMessage('Error updating booking', 'error');
    }
}

// Delete booking
async function deleteBooking(id) {
    if (!confirm('Are you sure you want to delete this booking?')) {
        return;
    }
    
    try {
        const response = await fetch(`${BOOKINGS_URL}/${id}`, {
            method: 'DELETE'
        });
        
        const data = await response.json();
        
        if (data.status === 'success') {
            showMessage('Booking deleted successfully!', 'success');
            loadBookings();
        } else {
            showMessage(data.message || 'Error deleting booking', 'error');
        }
    } catch (error) {
        console.error('Error:', error);
        showMessage('Error deleting booking', 'error');
    }
}

// Show message
function showMessage(message, type) {
    messageDiv.textContent = message;
    messageDiv.className = `message ${type}`;
    
    setTimeout(() => {
        messageDiv.className = 'message';
    }, 3000);
}
