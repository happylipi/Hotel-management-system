// API URLs
const API_BASE = '/api';
const GUESTS_URL = `${API_BASE}/guests`;

// DOM Elements
const guestForm = document.getElementById('guest-form');
const messageDiv = document.getElementById('message');
const guestsTbody = document.getElementById('guests-tbody');

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    loadGuests();
    guestForm.addEventListener('submit', handleAddGuest);
});

// Load all guests
async function loadGuests() {
    try {
        const response = await fetch(GUESTS_URL);
        const data = await response.json();
        
        if (data.status === 'success') {
            displayGuests(data.data || []);
        } else {
            showMessage('Error loading guests', 'error');
        }
    } catch (error) {
        console.error('Error:', error);
        showMessage('Error loading guests', 'error');
    }
}

// Display guests in table
function displayGuests(guests) {
    guestsTbody.innerHTML = '';
    
    if (guests.length === 0) {
        guestsTbody.innerHTML = '<tr><td colspan="8" style="text-align: center; padding: 2rem;">No guests found</td></tr>';
        return;
    }
    
    guests.forEach(guest => {
        const row = document.createElement('tr');
        row.innerHTML = `
            <td>${guest.id}</td>
            <td>${guest.first_name}</td>
            <td>${guest.last_name}</td>
            <td>${guest.email}</td>
            <td>${guest.phone}</td>
            <td>${guest.city || '-'}</td>
            <td>${guest.country || '-'}</td>
            <td>
                <button class="btn btn-edit" onclick="editGuest(${guest.id})">Edit</button>
                <button class="btn btn-danger" onclick="deleteGuest(${guest.id})">Delete</button>
            </td>
        `;
        guestsTbody.appendChild(row);
    });
}

// Handle add guest
async function handleAddGuest(e) {
    e.preventDefault();
    
    const guestData = {
        first_name: document.getElementById('first-name').value,
        last_name: document.getElementById('last-name').value,
        email: document.getElementById('email').value,
        phone: document.getElementById('phone').value,
        address: document.getElementById('address').value,
        city: document.getElementById('city').value,
        country: document.getElementById('country').value
    };
    
    try {
        const response = await fetch(GUESTS_URL, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(guestData)
        });
        
        const data = await response.json();
        
        if (data.status === 'success') {
            showMessage('Guest added successfully!', 'success');
            guestForm.reset();
            loadGuests();
        } else {
            showMessage(data.message || 'Error adding guest', 'error');
        }
    } catch (error) {
        console.error('Error:', error);
        showMessage('Error adding guest', 'error');
    }
}

// Edit guest
async function editGuest(id) {
    try {
        const response = await fetch(`${GUESTS_URL}/${id}`);
        const data = await response.json();
        
        if (data.status === 'success') {
            const guest = data.data;
            document.getElementById('first-name').value = guest.first_name;
            document.getElementById('last-name').value = guest.last_name;
            document.getElementById('email').value = guest.email;
            document.getElementById('phone').value = guest.phone;
            document.getElementById('address').value = guest.address || '';
            document.getElementById('city').value = guest.city || '';
            document.getElementById('country').value = guest.country || '';
            
            // Change form submit to update
            guestForm.onsubmit = async (e) => {
                e.preventDefault();
                await updateGuest(id);
            };
            
            // Change button text
            const submitBtn = guestForm.querySelector('button[type="submit"]');
            submitBtn.textContent = 'Update Guest';
            
            window.scrollTo(0, 0);
        }
    } catch (error) {
        console.error('Error:', error);
        showMessage('Error loading guest details', 'error');
    }
}

// Update guest
async function updateGuest(id) {
    const guestData = {
        first_name: document.getElementById('first-name').value,
        last_name: document.getElementById('last-name').value,
        email: document.getElementById('email').value,
        phone: document.getElementById('phone').value,
        address: document.getElementById('address').value,
        city: document.getElementById('city').value,
        country: document.getElementById('country').value
    };
    
    try {
        const response = await fetch(`${GUESTS_URL}/${id}`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(guestData)
        });
        
        const data = await response.json();
        
        if (data.status === 'success') {
            showMessage('Guest updated successfully!', 'success');
            guestForm.reset();
            guestForm.onsubmit = handleAddGuest;
            document.querySelector('button[type="submit"]').textContent = 'Add Guest';
            loadGuests();
        } else {
            showMessage(data.message || 'Error updating guest', 'error');
        }
    } catch (error) {
        console.error('Error:', error);
        showMessage('Error updating guest', 'error');
    }
}

// Delete guest
async function deleteGuest(id) {
    if (!confirm('Are you sure you want to delete this guest?')) {
        return;
    }
    
    try {
        const response = await fetch(`${GUESTS_URL}/${id}`, {
            method: 'DELETE'
        });
        
        const data = await response.json();
        
        if (data.status === 'success') {
            showMessage('Guest deleted successfully!', 'success');
            loadGuests();
        } else {
            showMessage(data.message || 'Error deleting guest', 'error');
        }
    } catch (error) {
        console.error('Error:', error);
        showMessage('Error deleting guest', 'error');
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
