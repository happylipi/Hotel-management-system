// Rooms Management
let editingRoomId = null;

// DOM Elements
const addRoomBtn = document.getElementById('add-room-btn');
const roomFormModal = document.getElementById('room-form-modal');
const roomForm = document.getElementById('room-form');
const closeFormBtn = document.getElementById('close-form');
const cancelFormBtn = document.getElementById('cancel-form');
const roomsTbody = document.getElementById('rooms-tbody');
const deleteModal = document.getElementById('delete-modal');
const confirmDeleteBtn = document.getElementById('confirm-delete');
const cancelDeleteBtn = document.getElementById('cancel-delete');

let deleteRoomId = null;

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    loadRooms();
    setupEventListeners();
});

function setupEventListeners() {
    addRoomBtn.addEventListener('click', () => openForm());
    roomForm.addEventListener('submit', handleSaveRoom);
    closeFormBtn.addEventListener('click', () => closeForm());
    cancelFormBtn.addEventListener('click', () => closeForm());
    cancelDeleteBtn.addEventListener('click', () => closeDeleteModal());
    confirmDeleteBtn.addEventListener('click', () => confirmDelete());
}

// Load all rooms
async function loadRooms() {
    try {
        const response = await apiRequest('/rooms');
        const rooms = response.data || response;
        
        if (!Array.isArray(rooms) || rooms.length === 0) {
            roomsTbody.innerHTML = '<tr class="no-data-row"><td colspan="6">No rooms found</td></tr>';
            return;
        }

        roomsTbody.innerHTML = rooms.map(room => `
            <tr>
                <td>${room.id}</td>
                <td>${room.room_number || ''}</td>
                <td>${room.room_type || ''}</td>
                <td>${room.capacity || '-'}</td>
                <td>${formatCurrency(room.price_per_night || 0)}</td>
                <td><span class="badge ${room.status === 'available' ? 'badge-success' : 'badge-danger'}">${(room.status || '').replace(/(^|_)([a-z])/g, (m,p,c)=>c.toUpperCase())}</span></td>
                <td class="actions">
                    <button class="btn btn-sm btn-info" onclick="editRoom(${room.id})">Edit</button>
                    <button class="btn btn-sm btn-danger" onclick="deleteRoom(${room.id})">Delete</button>
                </td>
            </tr>
        `).join('');
    } catch (error) {
        console.error('Error loading rooms:', error);
        roomsTbody.innerHTML = '<tr class="no-data-row"><td colspan="6">Error loading rooms</td></tr>';
        showNotification('Error loading rooms', 'error');
    }
}

function openForm(roomId = null) {
    editingRoomId = roomId;
    const formTitle = document.getElementById('form-title');
    const roomId_input = document.getElementById('room-id');
    const roomNumber = document.getElementById('room-number');
    const roomType = document.getElementById('room-type');
    const capacity = document.getElementById('capacity');
    const price = document.getElementById('price');
    const available = document.getElementById('available');

    if (roomId) {
        formTitle.textContent = 'Edit Room';
        loadRoomData(roomId).then(room => {
            roomId_input.value = room.id;
            roomNumber.value = room.room_number || '';
            roomType.value = room.room_type || '';
            capacity.value = room.capacity || '';
            price.value = room.price_per_night || '';
            // map status to available checkbox
            available.checked = (room.status || 'available') === 'available';
        });
    } else {
        formTitle.textContent = 'Add Room';
        roomId_input.value = '';
        roomForm.reset();
        capacity.value = '';
        available.checked = true;
    }

    roomFormModal.classList.remove('hidden');
}

function closeForm() {
    roomFormModal.classList.add('hidden');
    roomForm.reset();
    editingRoomId = null;
}

async function loadRoomData(roomId) {
    const response = await apiRequest(`/rooms/${roomId}`);
    return response.data || response;
}

async function handleSaveRoom(e) {
    e.preventDefault();

    const roomId = document.getElementById('room-id').value;
    const room_number = document.getElementById('room-number').value;
    const room_type = document.getElementById('room-type').value;
    const price = document.getElementById('price').value;
    const available = document.getElementById('available').checked;
    // capacity may not be present in the form; default to 1 if missing
    const capacityEl = document.getElementById('capacity');
    const capacity = capacityEl ? parseInt(capacityEl.value) || 1 : 1;

    if (!room_number || !room_type || !price) {
        showNotification('Please fill in all required fields', 'error');
        return;
    }

    const data = { 
        room_number, 
        room_type, 
        price_per_night: parseFloat(price), 
        status: available ? 'available' : 'occupied',
        capacity: capacity
    };

    try {
        let response;
        if (roomId) {
            response = await apiRequest(`/rooms/${roomId}`, 'PUT', data);
            showNotification('Room updated successfully', 'success');
        } else {
            response = await apiRequest('/rooms', 'POST', data);
            showNotification('Room added successfully', 'success');
        }

        closeForm();
        loadRooms();
    } catch (error) {
        console.error('Error saving room:', error);
        showNotification('Error saving room', 'error');
    }
}

function editRoom(roomId) {
    openForm(roomId);
}

function deleteRoom(roomId) {
    deleteRoomId = roomId;
    document.getElementById('delete-message').textContent = 'Are you sure you want to delete this room?';
    deleteModal.classList.remove('hidden');
}

function closeDeleteModal() {
    deleteModal.classList.add('hidden');
    deleteRoomId = null;
}
async function confirmDelete() {
    if (!deleteRoomId) return;

    try {
        await apiRequest(`/rooms/${deleteRoomId}`, 'DELETE');
        showNotification('Room deleted successfully', 'success');
        closeDeleteModal();
        loadRooms();
    } catch (error) {
        console.error('Error deleting room:', error);
        showNotification('Error deleting room', 'error');
    }
}
