// Dashboard functionality
document.addEventListener('DOMContentLoaded', () => {
    loadDashboardStats();
    loadRecentBookings();
});

async function loadDashboardStats() {
    try {
        // Load guest count
        const guestResponse = await apiRequest('/guests');
        const guests = guestResponse.data || guestResponse;
        document.getElementById('guest-count').textContent = Array.isArray(guests) ? guests.length : 0;

        // Load room stats
        const roomResponse = await apiRequest('/rooms');
        const rooms = roomResponse.data || roomResponse;
        const roomCount = Array.isArray(rooms) ? rooms.length : 0;
        const availableRooms = Array.isArray(rooms) ? rooms.filter(r => r.available).length : 0;
        
        document.getElementById('room-count').textContent = roomCount;
        document.getElementById('available-rooms').textContent = availableRooms;

        // Load booking stats
        const bookingResponse = await apiRequest('/bookings');
        const bookings = bookingResponse.data || bookingResponse;
        const bookingCount = Array.isArray(bookings) ? bookings.length : 0;
        const confirmedBookings = Array.isArray(bookings) ? bookings.filter(b => b.status === 'confirmed').length : 0;
        
        document.getElementById('booking-count').textContent = bookingCount;
        document.getElementById('active-bookings').textContent = confirmedBookings;

        // Calculate occupancy rate
        if (roomCount > 0) {
            const occupancyRate = Math.round((bookingCount / roomCount) * 100);
            document.getElementById('occupancy-rate').textContent = occupancyRate + '%';
        }

        // Calculate average booking length
        if (Array.isArray(bookings) && bookings.length > 0) {
            let totalDays = 0;
            bookings.forEach(booking => {
                if (booking.check_in && booking.check_out) {
                    totalDays += calculateDays(booking.check_in, booking.check_out);
                }
            });
            const avgDays = Math.round(totalDays / bookings.length);
            document.getElementById('avg-booking-length').textContent = avgDays + ' nights';
        }

    } catch (error) {
        console.error('Error loading dashboard stats:', error);
        showNotification('Error loading dashboard data', 'error');
    }
}

async function loadRecentBookings() {
    try {
        const response = await apiRequest('/bookings');
        const bookings = response.data || response;
        const recentBookingsList = document.getElementById('recent-bookings-list');

        if (!Array.isArray(bookings) || bookings.length === 0) {
            recentBookingsList.innerHTML = '<p class="no-data">No bookings found</p>';
            return;
        }

        // Get recent bookings (last 5)
        const recent = bookings.slice(-5).reverse();

        let html = '<div class="bookings-grid">';
        for (const booking of recent) {
            // Fetch guest and room names
            let guestName = 'Unknown Guest';
            let roomNumber = 'Unknown Room';

            try {
                if (booking.guest_id) {
                    const guestResponse = await apiRequest(`/guests/${booking.guest_id}`);
                    guestName = guestResponse.data?.name || guestResponse.name || 'Unknown Guest';
                }
                if (booking.room_id) {
                    const roomResponse = await apiRequest(`/rooms/${booking.room_id}`);
                    roomNumber = roomResponse.data?.room_number || roomResponse.room_number || 'Unknown Room';
                }
            } catch (error) {
                console.log('Error fetching guest/room details:', error);
            }

            const statusClass = `status-${booking.status}`;
            html += `
                <div class="booking-card">
                    <div class="booking-header">
                        <h3>${guestName}</h3>
                        <span class="badge ${statusClass}">${booking.status}</span>
                    </div>
                    <div class="booking-details">
                        <p><strong>Room:</strong> ${roomNumber}</p>
                        <p><strong>Check-in:</strong> ${formatDate(booking.check_in)}</p>
                        <p><strong>Check-out:</strong> ${formatDate(booking.check_out)}</p>
                    </div>
                </div>
            `;
        }
        html += '</div>';

        recentBookingsList.innerHTML = html;
    } catch (error) {
        console.error('Error loading recent bookings:', error);
        document.getElementById('recent-bookings-list').innerHTML = 
            '<p class="no-data">Error loading bookings</p>';
    }
}
