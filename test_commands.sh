#!/bin/bash

# Hotel Management System - API Test Commands
# This script provides curl commands to test all API endpoints

BASE_URL="http://localhost:5000"

echo "=================================================="
echo "Hotel Management System - API Test Commands"
echo "=================================================="
echo ""
echo "Make sure the server is running: python app.py"
echo ""

# ==================== HEALTH CHECK ====================
echo "1. HEALTH CHECK"
echo "---"
echo "curl -X GET $BASE_URL/health"
echo ""

# ==================== ROOT ENDPOINT ====================
echo "2. ROOT ENDPOINT (API Info)"
echo "---"
echo "curl -X GET $BASE_URL/"
echo ""

# ==================== GUEST ENDPOINTS ====================
echo "3. CREATE GUEST"
echo "---"
echo "curl -X POST $BASE_URL/api/guests \\"
echo "  -H 'Content-Type: application/json' \\"
echo "  -d '{\"name\": \"John Doe\", \"email\": \"john@example.com\", \"phone\": \"555-1234\"}'"
echo ""

echo "4. GET ALL GUESTS"
echo "---"
echo "curl -X GET $BASE_URL/api/guests"
echo ""

echo "5. GET GUEST BY ID"
echo "---"
echo "curl -X GET $BASE_URL/api/guests/1"
echo ""

echo "6. UPDATE GUEST"
echo "---"
echo "curl -X PUT $BASE_URL/api/guests/1 \\"
echo "  -H 'Content-Type: application/json' \\"
echo "  -d '{\"name\": \"Jane Doe\", \"email\": \"jane@example.com\", \"phone\": \"555-5678\"}'"
echo ""

echo "7. DELETE GUEST"
echo "---"
echo "curl -X DELETE $BASE_URL/api/guests/1"
echo ""

# ==================== ROOM ENDPOINTS ====================
echo "8. CREATE ROOM"
echo "---"
echo "curl -X POST $BASE_URL/api/rooms \\"
echo "  -H 'Content-Type: application/json' \\"
echo "  -d '{\"room_number\": \"101\", \"room_type\": \"Single\", \"price\": 100, \"available\": true}'"
echo ""

echo "9. GET ALL ROOMS"
echo "---"
echo "curl -X GET $BASE_URL/api/rooms"
echo ""

echo "10. GET ROOM BY ID"
echo "---"
echo "curl -X GET $BASE_URL/api/rooms/1"
echo ""

echo "11. UPDATE ROOM"
echo "---"
echo "curl -X PUT $BASE_URL/api/rooms/1 \\"
echo "  -H 'Content-Type: application/json' \\"
echo "  -d '{\"room_number\": \"101\", \"room_type\": \"Double\", \"price\": 150, \"available\": false}'"
echo ""

echo "12. DELETE ROOM"
echo "---"
echo "curl -X DELETE $BASE_URL/api/rooms/1"
echo ""

# ==================== BOOKING ENDPOINTS ====================
echo "13. CREATE BOOKING"
echo "---"
echo "curl -X POST $BASE_URL/api/bookings \\"
echo "  -H 'Content-Type: application/json' \\"
echo "  -d '{\"guest_id\": 1, \"room_id\": 1, \"check_in\": \"2026-02-10\", \"check_out\": \"2026-02-15\", \"status\": \"confirmed\"}'"
echo ""

echo "14. GET ALL BOOKINGS"
echo "---"
echo "curl -X GET $BASE_URL/api/bookings"
echo ""

echo "15. GET BOOKING BY ID"
echo "---"
echo "curl -X GET $BASE_URL/api/bookings/1"
echo ""

echo "16. UPDATE BOOKING"
echo "---"
echo "curl -X PUT $BASE_URL/api/bookings/1 \\"
echo "  -H 'Content-Type: application/json' \\"
echo "  -d '{\"guest_id\": 1, \"room_id\": 2, \"check_in\": \"2026-02-10\", \"check_out\": \"2026-02-20\", \"status\": \"cancelled\"}'"
echo ""

echo "17. DELETE BOOKING"
echo "---"
echo "curl -X DELETE $BASE_URL/api/bookings/1"
echo ""

echo "=================================================="
echo "QUICK TEST SUITE"
echo "=================================================="
echo ""
echo "Run these commands to test the complete workflow:"
echo ""
echo "# Create a guest"
echo "GUEST_ID=\$(curl -s -X POST $BASE_URL/api/guests -H 'Content-Type: application/json' -d '{\"name\": \"Test Guest\", \"email\": \"test@example.com\", \"phone\": \"555-9999\"}' | grep -o '\"id\": [0-9]*' | grep -o '[0-9]*')"
echo ""
echo "# Create a room"
echo "ROOM_ID=\$(curl -s -X POST $BASE_URL/api/rooms -H 'Content-Type: application/json' -d '{\"room_number\": \"999\", \"room_type\": \"Deluxe\", \"price\": 200, \"available\": true}' | grep -o '\"id\": [0-9]*' | grep -o '[0-9]*')"
echo ""
echo "# Create a booking"
echo "curl -X POST $BASE_URL/api/bookings -H 'Content-Type: application/json' -d \"{\\\"guest_id\\\": \$GUEST_ID, \\\"room_id\\\": \$ROOM_ID, \\\"check_in\\\": \\\"2026-02-10\\\", \\\"check_out\\\": \\\"2026-02-15\\\", \\\"status\\\": \\\"confirmed\\\"}\""
echo ""
echo "=================================================="
