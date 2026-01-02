# flight Scheduling & Management 
flights = [
    {
        "id": "OM-MCT-01",
        "destination": "Muscat, Oman",
        "date": "2025-02-22",
        "time": "05:15 PM",
        "normal_seats": list(range(1, 46)),
        "vip_seats": list(range(46, 61)),
        "bookings": [
            {"name": "Mariam", "seat": 5, "ticket": "OMMCT001"},
            {"name": "Faris", "seat": 10, "ticket": "OMMCT002"}
        ],
        "status": "On Time"
    },
    {
        "id": "US-CHI-01",
        "destination": "Chicago, USA",
        "date": "2025-02-12",
        "time": "03:30 AM",
        "normal_seats": list(range(1, 61)),
        "vip_seats": list(range(61, 76)),
        "bookings": [
            {"name": "Mohamed", "seat": 15, "ticket": "USCHI001"},
            {"name": "Abdallah", "seat": 25, "ticket": "USCHI002"},
            {"name": "El Badrawy", "seat": 30, "ticket": "USCHI003"}
        ],
        "status": "On Time"
    },
    {
        "id": "UK-LON-01",
        "destination": "London, UK",
        "date": "2025-02-03",
        "time": "10:00 AM",
        "normal_seats": list(range(1, 31)),
        "vip_seats": list(range(31, 41)),
        "bookings": [
            {"name": "Ahmed", "seat": 3, "ticket": "UKLON001"},
            {"name": "Ibrahim", "seat": 6, "ticket": "UKLON002"},
            {"name": "Esraa", "seat": 9, "ticket": "UKLON003"}
        ],
        "status": "On Time"
    },
    {
        "id": "JP-TYO-01",
        "destination": "Tokyo, Japan",
        "date": "2025-02-05",
        "time": "02:00 AM",
        "normal_seats": list(range(1, 31)),
        "vip_seats": list(range(31, 41)),
        "bookings": [
            {"name": "Essam", "seat": 8, "ticket": "JPTYO001"},
            {"name": "El Sayed", "seat": 12, "ticket": "JPTYO002"}
        ],
        "status": "On Time"
    },
    {
        "id": "US-NYC-01",
        "destination": "New York, USA",
        "date": "2025-02-07",
        "time": "08:00 PM",
        "normal_seats": list(range(1, 31)),
        "vip_seats": list(range(31, 41)),
        "bookings": [
            {"name": "Saad", "seat": 10, "ticket": "USNYC001"},
            {"name": "Ali", "seat": 15, "ticket": "USNYC002"},
            {"name": "Hanin", "seat": 20, "ticket": "USNYC003"},
            {"name": "Shahed", "seat": 25, "ticket": "USNYC004"}
        ],
        "status": "On Time"
    },
    {
        "id": "AE-DXB-01",
        "destination": "Dubai, UAE",
        "date": "2025-02-09",
        "time": "12:00 PM",
        "normal_seats": list(range(1, 31)),
        "vip_seats": list(range(31, 41)),
        "bookings": [
            {"name": "Heba", "seat": 2, "ticket": "AEDXB001"},
            {"name": "Nora", "seat": 5, "ticket": "AEDXB002"},
            {"name": "Hany", "seat": 10, "ticket": "AEDXB003"}
        ],
        "status": "On Time"
    },
    {
        "id": "ES-BCN-01",
        "destination": "Barcelona, Spain",
        "date": "2025-02-25",
        "time": "12:20 PM",
        "normal_seats": list(range(1, 46)),
        "vip_seats": list(range(46, 61)),
        "bookings": [
            {"name": "Hisham", "seat": 3, "ticket": "ESBCN001"},
            {"name": "Magdy", "seat": 10, "ticket": "ESBCN002"},
            {"name": "Haitham", "seat": 20, "ticket": "ESBCN003"}
        ],
        "status": "On Time"
    },
    {
        "id": "DE-BER-01",
        "destination": "Berlin, Germany",
        "date": "2025-02-27",
        "time": "09:10 AM",
        "normal_seats": list(range(1, 51)),
        "vip_seats": list(range(51, 66)),
        "bookings": [
            {"name": "Nadia", "seat": 5, "ticket": "DEBER001"},
            {"name": "Mariam", "seat": 8, "ticket": "DEBER002"}
        ],
        "status": "On Time"
    },
    {
        "id": "CH-ZRH-01",
        "destination": "Zurich, Switzerland",
        "date": "2025-02-28",
        "time": "11:35 AM",
        "normal_seats": list(range(1, 41)),
        "vip_seats": list(range(41, 56)),
        "bookings": [
            {"name": "Mariam", "seat": 1, "ticket": "CHZRH001"},
            {"name": "Fares", "seat": 12, "ticket": "CHZRH002"},
            {"name": "Mohamed", "seat": 25, "ticket": "CHZRH003"},
            {"name": "Abdallah", "seat": 30, "ticket": "CHZRH004"}
        ],
        "status": "On Time"
    }
]

def search_flights(search_value, search_type="destination"):
    results = []
    if search_type == "both":
        destination, time = search_value
        for flight in flights:
            if destination.lower() in flight["destination"].lower() and time in flight["time"]:
                results.append(flight)
    elif search_type == "destination":
        destination = search_value
        for flight in flights:
            if destination.lower() in flight["destination"].lower():
                results.append(flight)
    elif search_type == "time":
        time = search_value
        for flight in flights:
            if time in flight["time"]:
                results.append(flight)
    return results

def add_flight(flight_id, destination, date, time, gate, status="On Time"):
    for f in flights:
        if f["id"] == flight_id:
            return "Flight ID already exists."
    
    flights.append({
        "id": flight_id,
        "destination": destination,
        "date": date,
        "time": time,
        "gate": gate,
        "status": status,
        "normal_seats": list(range(1, 30)),
        "vip_seats": list(range(31, 40)),
        "bookings": []
    })
    return "Flight added."

def book_flight(flight_id, passenger_name, phone, seat_number, seat_type):
    for flight in flights:
        if flight["id"] == flight_id:
            if seat_type == "Normal" and seat_number not in flight["normal_seats"]:
                return "Normal seat not available"
            elif seat_type == "VIP" and seat_number not in flight["vip_seats"]:
                return "VIP seat not available"
            
            flight["bookings"].append({
                "name": passenger_name, 
                "phone": phone,
                "seat": seat_number, 
                "type": seat_type
            })
            
            if seat_type == "Normal":
                flight["normal_seats"].remove(seat_number)
            else:
                flight["vip_seats"].remove(seat_number)
                
            return "Booking successful"
    return "Flight not found"

def get_flight_passengers(flight_id):
    for flight in flights:
        if flight["id"] == flight_id:
            return flight["bookings"]
    return []

def add_passenger_to_flight(new_passenger):
    passengers = get_flight_passengers(new_passenger["flight_id"])
    passengers.append(new_passenger)
    
    for flight in flights:
        if flight["id"] == new_passenger["flight_id"]:
            flight["bookings"] = passengers
            print(f"Passenger {new_passenger['name']} added to flight {flight['id']}")
            break

def get_available_seats(flight_id):
    for flight in flights:
        if flight["id"] == flight_id:
            available_normal_seats = len(flight["normal_seats"]) - len([booking for booking in flight["bookings"] if booking.get("type") == "Normal"])
            available_vip_seats = len(flight["vip_seats"]) - len([booking for booking in flight["bookings"] if booking.get("type") == "VIP"])

            return available_normal_seats + available_vip_seats

    return 0
