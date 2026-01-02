# Check_in tickets_code
import tkinter as tk
from collections import deque
from datetime import datetime, time
from flight_scheduling_management import get_flight_passengers 

checkin_queue = deque()
# open queue from type (double-ended queue)
checkedin_stack = []
used_tickets = set()

# Check-in closing time
checkin_close_time = time(22, 0)  # 10:00 PM

# Loading passengers into queue
def loadCheckinQueue(flight_id):
    checkin_queue.clear()     # to prevent mixing with the current flight with other destininations
    checkedin_stack.clear()   
    used_tickets.clear()      

    passengers = get_flight_passengers(flight_id)

    if not passengers:
        return "No passengers booked this flight."

    for passenger in passengers:
        checkin_queue.append(passenger)

    return "Passengers are added to check-in queue."


# Check-in passenger (Queue → Stack)
def checked_in_passenger():
    current_time = datetime.now().time()

    if current_time > checkin_close_time:
        return "Check-in is closed."

    if not checkin_queue:
        return "No passengers are waiting for check-in."

    passenger = checkin_queue.popleft()  # FIFO → LIFO

# Prevent duplicate check-in
    if passenger["seat"] in used_tickets:
        return "Duplicate ticket is detected."

    used_tickets.add(passenger["seat"])
    checkedin_stack.append(passenger)

    return f"{passenger['name']} has checked in successfully."


# Cancel last check-in if passenger data is wrong, so we must delete from the stack the top (Stack = LIFO)
def cancel_last_checkin():
    if not checkedin_stack:
        return "No check-in to cancel."

    passenger = checkedin_stack.pop()  # LIFO
    used_tickets.remove(passenger["seat"])
    checkin_queue.appendleft(passenger)

    return f"Check-in canceled for {passenger['name']}."


# Search passenger by name or seat number
def search_passenger(key):
    for passenger in list(checkin_queue) + checkedin_stack:
        if passenger["name"] == key or passenger["seat"] == key:
            return passenger
        
    return "Passenger not found."
