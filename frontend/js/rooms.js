// API URLs
const API_BASE = '/api';
const ROOMS_URL = `${API_BASE}/rooms`;

// DOM Elements
const roomForm = document.getElementById('room-form');
const messageDiv = document.getElementById('message');
const roomsTbody = document.getElementById('rooms-tbody');

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    loadRooms();
    roomForm.addEventListener('submit', handleAddRoom);
});

// Load all rooms
async function loadRooms() {
    try {
        const response = await fetch(ROOMS_URL);
        const data = await response.json();
        
        if (data.status === 'success') {
            displayRooms(data.data || []);
        } else {
            showMessage('Error loading rooms', 'error');
        }
    } catch (error) {
        console.error('Error:', error);
        showMessage('Error loading rooms', 'error');
    }
}

// Display rooms in table
function displayRooms(rooms) {
    roomsTbody.innerHTML = '';
    
    if (rooms.length === 0) {
        roomsTbody.innerHTML = '<tr><td colspan="7" style="text-align: center; padding: 2rem;">No rooms found</td></tr>';
        return;
    }
    
    rooms.forEach(room => {
        const statusClass = `status-${room.status}`;
        const row = document.createElement('tr');
        row.innerHTML = `
            <td>${room.id}</td>
            <td>${room.room_number}</td>
            <td>${room.room_type}</td>
            <td>${room.capacity}</td>
            <td>$${parseFloat(room.price_per_night).toFixed(2)}</td>
            <td><span class="status-badge ${statusClass}">${room.status}</span></td>
            <td>
                <button class="btn btn-edit" onclick="editRoom(${room.id})">Edit</button>
                <button class="btn btn-danger" onclick="deleteRoom(${room.id})">Delete</button>
            </td>
        `;
        roomsTbody.appendChild(row);
    });
}

// Handle add room
async function handleAddRoom(e) {
    e.preventDefault();
    
    const roomData = {
        room_number: document.getElementById('room-number').value,
        room_type: document.getElementById('room-type').value,
        capacity: parseInt(document.getElementById('capacity').value),
        price_per_night: parseFloat(document.getElementById('price-per-night').value),
        status: document.getElementById('status').value,
        description: document.getElementById('description').value
    };
    
    try {
        const response = await fetch(ROOMS_URL, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(roomData)
        });
        
        const data = await response.json();
        
        if (data.status === 'success') {
            showMessage('Room added successfully!', 'success');
            roomForm.reset();
            loadRooms();
        } else {
            showMessage(data.message || 'Error adding room', 'error');
        }
    } catch (error) {
        console.error('Error:', error);
        showMessage('Error adding room', 'error');
    }
}

// Edit room
async function editRoom(id) {
    try {
        const response = await fetch(`${ROOMS_URL}/${id}`);
        const data = await response.json();
        
        if (data.status === 'success') {
            const room = data.data;
            document.getElementById('room-number').value = room.room_number;
            document.getElementById('room-type').value = room.room_type;
            document.getElementById('capacity').value = room.capacity;
            document.getElementById('price-per-night').value = room.price_per_night;
            document.getElementById('status').value = room.status;
            document.getElementById('description').value = room.description || '';
            
            // Change form submit to update
            roomForm.onsubmit = async (e) => {
                e.preventDefault();
                await updateRoom(id);
            };
            
            // Change button text
            const submitBtn = roomForm.querySelector('button[type="submit"]');
            submitBtn.textContent = 'Update Room';
            
            window.scrollTo(0, 0);
        }
    } catch (error) {
        console.error('Error:', error);
        showMessage('Error loading room details', 'error');
    }
}

// Update room
async function updateRoom(id) {
    const roomData = {
        room_number: document.getElementById('room-number').value,
        room_type: document.getElementById('room-type').value,
        capacity: parseInt(document.getElementById('capacity').value),
        price_per_night: parseFloat(document.getElementById('price-per-night').value),
        status: document.getElementById('status').value,
        description: document.getElementById('description').value
    };
    
    try {
        const response = await fetch(`${ROOMS_URL}/${id}`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(roomData)
        });
        
        const data = await response.json();
        
        if (data.status === 'success') {
            showMessage('Room updated successfully!', 'success');
            roomForm.reset();
            roomForm.onsubmit = handleAddRoom;
            document.querySelector('button[type="submit"]').textContent = 'Add Room';
            loadRooms();
        } else {
            showMessage(data.message || 'Error updating room', 'error');
        }
    } catch (error) {
        console.error('Error:', error);
        showMessage('Error updating room', 'error');
    }
}

// Delete room
async function deleteRoom(id) {
    if (!confirm('Are you sure you want to delete this room?')) {
        return;
    }
    
    try {
        const response = await fetch(`${ROOMS_URL}/${id}`, {
            method: 'DELETE'
        });
        
        const data = await response.json();
        
        if (data.status === 'success') {
            showMessage('Room deleted successfully!', 'success');
            loadRooms();
        } else {
            showMessage(data.message || 'Error deleting room', 'error');
        }
    } catch (error) {
        console.error('Error:', error);
        showMessage('Error deleting room', 'error');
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
