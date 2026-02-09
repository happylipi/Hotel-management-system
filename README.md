# Hotel-management-system

## Data Flow Diagrams (DFD)

Below are three levels of Data Flow Diagrams for the Hotel Management System, rendered with Mermaid using left-to-right layout (`graph LR`).

### Context Diagram (Level 0)
```mermaid
graph LR
	Guest["Guest (External)"] -->|Book/Cancel/Query| System["Hotel Management System"]
	System -->|Confirm/Notify| Guest
	HotelAdmin["Hotel Admin (External)"] -->|Manage Rooms/Bookings| System
	System -->|Reports/Status| HotelAdmin
```

### Level 1 DFD (High-level processes)
```mermaid
graph LR
	Guest["Guest"] -->|Create booking| P1["P1: Booking Service"]
	P1 -->|Save booking| DS1[("D1: Bookings DB")]
	Guest -->|Register/Update| P2["P2: Guest Service"]
	P2 -->|Save guest| DS2[("D2: Guests DB")]
	P3["P3: Room Service"] -->|Update availability| DS3[("D3: Rooms DB")]
	P1 -->|Check availability| P3
	HotelAdmin -->|Manage rooms| P3
	HotelAdmin -->|View reports| P4["P4: Reporting"]
	P4 --> DS1
	P4 --> DS3
```

### Level 2 DFD (Detailed booking flow)
```mermaid
graph LR
	Guest -->|Select dates & room| UI["Booking UI"]
	UI -->|Request availability| API["API Gateway"]
	API -->|Validate & route| P1["Booking Service: Validate Booking"]
	P1 -->|Query rooms| P3["Room Service: Availability Check"]
	P3 --> DS3[("Rooms DB")]
	P1 -->|Create booking record| DS1[("Bookings DB")]
	P1 -->|Notify guest| NOTIF["Notification Service"]
	NOTIF --> Guest
	Admin["Hotel Admin"] -->|Approve/Cancel| P1
```

These diagrams can be rendered in Markdown viewers that support Mermaid (e.g., GitHub, VS Code with Mermaid preview, or many static site generators).
