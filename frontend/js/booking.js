// Bookings Management
let editingBookingId = null;
let guestsCache = [];
let roomsCache = [];

// DOM Elements
const addBookingBtn = document.getElementById('add-booking-btn');
const bookingFormModal = document.getElementById('booking-form-modal');
const bookingForm = document.getElementById('booking-form');
const closeFormBtn = document.getElementById('close-form');
const cancelFormBtn = document.getElementById('cancel-form');
const bookingsTbody = document.getElementById('bookings-tbody');
const deleteModal = document.getElementById('delete-modal');
const confirmDeleteBtn = document.getElementById('confirm-delete');
const cancelDeleteBtn = document.getElementById('cancel-delete');

let deleteBookingId = null;

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    loadGuests();
    loadRooms();
    loadBookings();
    setupEventListeners();
});

function setupEventListeners() {
    addBookingBtn.addEventListener('click', () => openForm());
    bookingForm.addEventListener('submit', handleSaveBooking);
    closeFormBtn.addEventListener('click', () => closeForm());
    cancelFormBtn.addEventListener('click', () => closeForm());
    cancelDeleteBtn.addEventListener('click', () => closeDeleteModal());
    confirmDeleteBtn.addEventListener('click', () => confirmDelete());
}

// Load all guests
async function loadGuests() {
    try {
        const response = await apiRequest('/guests');
        guestsCache = response.data || response;
        const guestSelect = document.getElementById('guest-id');
        
        if (Array.isArray(guestsCache) && guestsCache.length > 0) {
            guestSelect.innerHTML = '<option value="">Select Guest</option>';
                guestSelect.innerHTML += guestsCache.map(guest => 
                    `<option value="${guest.id}">${(guest.first_name || '') + ' ' + (guest.last_name || '')}</option>`
                ).join('');
        }
    } catch (error) {
        console.error('Error loading guests:', error);
    }
}

// Load all rooms
async function loadRooms() {
    try {
        const response = await apiRequest('/rooms');
        roomsCache = response.data || response;
        const roomSelect = document.getElementById('room-id');
        
        if (Array.isArray(roomsCache) && roomsCache.length > 0) {
            roomSelect.innerHTML = '<option value="">Select Room</option>';
                roomSelect.innerHTML += roomsCache.map(room => 
                    `<option value="${room.id}">${room.room_number} - ${room.room_type} (${formatCurrency(room.price_per_night || 0)})</option>`
                ).join('');
        }
    } catch (error) {
        console.error('Error loading rooms:', error);
    }
}

// Load all bookings
async function loadBookings() {
    try {
        const response = await apiRequest('/bookings');
        const bookings = response.data || response;
        
        if (!Array.isArray(bookings) || bookings.length === 0) {
            bookingsTbody.innerHTML = '<tr class="no-data-row"><td colspan="7">No bookings found</td></tr>';
            return;
        }

            bookingsTbody.innerHTML = bookings.map(booking => {
                const guest = guestsCache.find(g => g.id === booking.guest_id);
                const room = roomsCache.find(r => r.id === booking.room_id);
                const guestName = guest ? ((guest.first_name || '') + ' ' + (guest.last_name || '')) : 'Unknown Guest';
                const roomNumber = room ? room.room_number : 'Unknown Room';
            
                return `
                    <tr>
                        <td>${booking.id}</td>
                        <td>${guestName}</td>
                        <td>${roomNumber}</td>
                        <td>${formatDate(booking.check_in_date)}</td>
                        <td>${formatDate(booking.check_out_date)}</td>
                        <td><span class="badge status-${booking.status}">${booking.status}</span></td>
                        <td class="actions">
                            <button class="btn btn-sm btn-info" onclick="editBooking(${booking.id})">Edit</button>
                            <button class="btn btn-sm btn-danger" onclick="deleteBooking(${booking.id})">Delete</button>
                        </td>
                    </tr>
                `;
            }).join('');
    } catch (error) {
        console.error('Error loading bookings:', error);
        bookingsTbody.innerHTML = '<tr class="no-data-row"><td colspan="7">Error loading bookings</td></tr>';
        showNotification('Error loading bookings', 'error');
    }
}

function openForm(bookingId = null) {
    editingBookingId = bookingId;
    const formTitle = document.getElementById('form-title');
    const bookingId_input = document.getElementById('booking-id');
    const guestId = document.getElementById('guest-id');
    const roomId = document.getElementById('room-id');
    const checkIn = document.getElementById('check-in');
    const checkOut = document.getElementById('check-out');
    const status = document.getElementById('status');

    if (bookingId) {
        formTitle.textContent = 'Edit Booking';
        loadBookingData(bookingId).then(booking => {
            bookingId_input.value = booking.id;
            guestId.value = booking.guest_id;
            roomId.value = booking.room_id;
                checkIn.value = booking.check_in_date;
                checkOut.value = booking.check_out_date;
            status.value = booking.status || 'pending';
        });
    } else {
        formTitle.textContent = 'Create Booking';
        bookingId_input.value = '';
        bookingForm.reset();
        status.value = 'confirmed';
    }

    bookingFormModal.classList.remove('hidden');
}

function closeForm() {
    bookingFormModal.classList.add('hidden');
    bookingForm.reset();
    editingBookingId = null;
}

async function loadBookingData(bookingId) {
    const response = await apiRequest(`/bookings/${bookingId}`);
    return response.data || response;
}

async function handleSaveBooking(e) {
    e.preventDefault();

    const bookingId = document.getElementById('booking-id').value;
    const guest_id = parseInt(document.getElementById('guest-id').value);
    const room_id = parseInt(document.getElementById('room-id').value);
    const check_in = document.getElementById('check-in').value;
    const check_out = document.getElementById('check-out').value;
    const status = document.getElementById('status').value;

    if (!guest_id || !room_id || !check_in || !check_out) {
        showNotification('Please fill in all required fields', 'error');
        return;
    }

    if (new Date(check_out) <= new Date(check_in)) {
        showNotification('Check-out date must be after check-in date', 'error');
        return;
    }

    // Backend expects check_in_date, check_out_date, number_of_guests
    const data = { guest_id, room_id, check_in_date: check_in, check_out_date: check_out, number_of_guests: 1, status };

    try {
        let response;
        if (bookingId) {
            response = await apiRequest(`/bookings/${bookingId}`, 'PUT', data);
            showNotification('Booking updated successfully', 'success');
        } else {
            response = await apiRequest('/bookings', 'POST', data);
            showNotification('Booking created successfully', 'success');
        }

        closeForm();
        loadBookings();
    } catch (error) {
        console.error('Error saving booking:', error);
        showNotification('Error saving booking', 'error');
    }
}

function editBooking(bookingId) {
    openForm(bookingId);
}

function deleteBooking(bookingId) {
    deleteBookingId = bookingId;
    document.getElementById('delete-message').textContent = 'Are you sure you want to delete this booking?';
    deleteModal.classList.remove('hidden');
}

function closeDeleteModal() {
    deleteModal.classList.add('hidden');
    deleteBookingId = null;
}

async function confirmDelete() {
    if (!deleteBookingId) return;

    try {
        await apiRequest(`/bookings/${deleteBookingId}`, 'DELETE');
        showNotification('Booking deleted successfully', 'success');
        closeDeleteModal();
        loadBookings();
    } catch (error) {
        console.error('Error deleting booking:', error);
        showNotification('Error deleting booking', 'error');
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
