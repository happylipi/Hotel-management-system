// Guests Management
let editingGuestId = null;

// DOM Elements
const addGuestBtn = document.getElementById('add-guest-btn');
const guestFormModal = document.getElementById('guest-form-modal');
const guestForm = document.getElementById('guest-form');
const closeFormBtn = document.getElementById('close-form');
const cancelFormBtn = document.getElementById('cancel-form');
const guestsTbody = document.getElementById('guests-tbody');
const deleteModal = document.getElementById('delete-modal');
const confirmDeleteBtn = document.getElementById('confirm-delete');
const cancelDeleteBtn = document.getElementById('cancel-delete');

let deleteGuestId = null;

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    loadGuests();
    setupEventListeners();
});

function setupEventListeners() {
    addGuestBtn.addEventListener('click', () => openForm());
    guestForm.addEventListener('submit', handleSaveGuest);
    closeFormBtn.addEventListener('click', () => closeForm());
    cancelFormBtn.addEventListener('click', () => closeForm());
    cancelDeleteBtn.addEventListener('click', () => closeDeleteModal());
    confirmDeleteBtn.addEventListener('click', () => confirmDelete());
}

// Load all guests
async function loadGuests() {
    try {
        const response = await apiRequest('/guests');
        const guestsRaw = response && typeof response === 'object' ? (response.data ?? response) : response;
        const guests = Array.isArray(guestsRaw) ? guestsRaw : [];

        if (guests.length === 0) {
            guestsTbody.innerHTML = '<tr class="no-data-row"><td colspan="5">No guests found</td></tr>';
            return;
        }

        // Build rows defensively
        const rows = [];
        for (const guest of guests) {
            try {
                const id = guest.id || '';
                const name = ((guest.first_name || '') + ' ' + (guest.last_name || '')).trim() || '';
                const email = guest.email || '';
                const phone = guest.phone || '';

                rows.push(`
                    <tr>
                        <td>${id}</td>
                        <td>${name}</td>
                        <td>${email}</td>
                        <td>${phone}</td>
                        <td class="actions">
                            <button class="btn btn-sm btn-info" onclick="editGuest(${id})">Edit</button>
                            <button class="btn btn-sm btn-danger" onclick="deleteGuest(${id})">Delete</button>
                        </td>
                    </tr>
                `);
            } catch (e) {
                console.warn('Skipping invalid guest row', e, guest);
            }
        }

        if (rows.length === 0) {
            guestsTbody.innerHTML = '<tr class="no-data-row"><td colspan="5">No guests found</td></tr>';
        } else {
            guestsTbody.innerHTML = rows.join('');
        }
    } catch (error) {
        console.error('Error loading guests:', error);
        guestsTbody.innerHTML = '<tr class="no-data-row"><td colspan="5">Error loading guests</td></tr>';
        showNotification('Error loading guests', 'error');
    }
}

function openForm(guestId = null) {
    editingGuestId = guestId;
    const formTitle = document.getElementById('form-title');
    const guestId_input = document.getElementById('guest-id');
    const guestName = document.getElementById('guest-name');
    const guestEmail = document.getElementById('guest-email');
    const guestPhone = document.getElementById('guest-phone');

    if (guestId) {
        formTitle.textContent = 'Edit Guest';
        loadGuestData(guestId).then(guest => {
            guestId_input.value = guest.id;
            guestName.value = ((guest.first_name || '') + ' ' + (guest.last_name || '')).trim();
            guestEmail.value = guest.email || '';
            guestPhone.value = guest.phone || '';
        });
    } else {
        formTitle.textContent = 'Add Guest';
        guestId_input.value = '';
        guestForm.reset();
    }

    guestFormModal.classList.remove('hidden');
}

function closeForm() {
    guestFormModal.classList.add('hidden');
    guestForm.reset();
    editingGuestId = null;
}

async function loadGuestData(guestId) {
    const response = await apiRequest(`/guests/${guestId}`);
    return response.data || response;
}

async function handleSaveGuest(e) {
    e.preventDefault();

    const guestId = document.getElementById('guest-id').value;
    const name = document.getElementById('guest-name').value;
    const email = document.getElementById('guest-email').value;
    const phone = document.getElementById('guest-phone').value;

    if (!name || !email || !phone) {
        showNotification('Please fill in all required fields', 'error');
        return;
    }

    if (!isValidEmail(email)) {
        showNotification('Please enter a valid email address', 'error');
        return;
    }

    // Split name into first and last
    const parts = name.trim().split(/\s+/);
    const first_name = parts.shift() || '';
    const last_name = parts.join(' ') || '';
    const data = { first_name, last_name, email, phone };

    try {
        let response;
        if (guestId) {
            response = await apiRequest(`/guests/${guestId}`, 'PUT', data);
            showNotification('Guest updated successfully', 'success');
        } else {
            response = await apiRequest('/guests', 'POST', data);
            showNotification('Guest added successfully', 'success');
        }

        closeForm();
        loadGuests();
    } catch (error) {
        console.error('Error saving guest:', error);
        showNotification('Error saving guest', 'error');
    }
}

function editGuest(guestId) {
    openForm(guestId);
}

function deleteGuest(guestId) {
    deleteGuestId = guestId;
    document.getElementById('delete-message').textContent = 'Are you sure you want to delete this guest?';
    deleteModal.classList.remove('hidden');
}

function closeDeleteModal() {
    deleteModal.classList.add('hidden');
    deleteGuestId = null;
}

async function confirmDelete() {
    if (!deleteGuestId) return;

    try {
        await apiRequest(`/guests/${deleteGuestId}`, 'DELETE');
        showNotification('Guest deleted successfully', 'success');
        closeDeleteModal();
        loadGuests();
    } catch (error) {
        console.error('Error deleting guest:', error);
        showNotification('Error deleting guest', 'error');
    }
}
