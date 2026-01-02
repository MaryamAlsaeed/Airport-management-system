import tkinter as tk
from tkinter import ttk
from flight_scheduling_management import flights  # Assuming this is where the flights data is stored

def create_add_passenger_page():
    add_passenger_window = tk.Toplevel()
    add_passenger_window.title("Add New Passenger")

    # Passenger Name
    passenger_name_label = tk.Label(add_passenger_window, text="Name:", font=("Helvetica", 12))
    passenger_name_label.pack(pady=10)
    passenger_name_entry = tk.Entry(add_passenger_window, font=("Helvetica", 12))
    passenger_name_entry.pack(pady=10)

    # Ticket Number
    ticket_number_label = tk.Label(add_passenger_window, text="Ticket Number:", font=("Helvetica", 12))
    ticket_number_label.pack(pady=10)
    ticket_number_entry = tk.Entry(add_passenger_window, font=("Helvetica", 12))
    ticket_number_entry.pack(pady=10)

    # Flight ID Dropdown
    flight_label = tk.Label(add_passenger_window, text="Flight ID:", font=("Helvetica", 12))
    flight_label.pack(pady=10)
    flight_dropdown = ttk.Combobox(add_passenger_window, font=("Helvetica", 12))
    flight_ids = [flight['id'] for flight in flights]
    flight_dropdown['values'] = flight_ids
    flight_dropdown.set("Select Flight")  # Default value
    flight_dropdown.pack(pady=10)

    # Seat Dropdown
    seat_label = tk.Label(add_passenger_window, text="Seat:", font=("Helvetica", 12))
    seat_label.pack(pady=10)
    seat_dropdown = ttk.Combobox(add_passenger_window, values=[
    "1", "2", "3", "4", "5", "6", "7", "8", "9", "10",
    "11", "12", "13", "14", "15", "16", "17", "18", "19", "20"], font=("Helvetica", 12))


    seat_dropdown.set("Select Seat")  # Default value
    seat_dropdown.pack(pady=10)

    # Class Dropdown
    class_label = tk.Label(add_passenger_window, text="Class:", font=("Helvetica", 12))
    class_label.pack(pady=10)
    class_dropdown = ttk.Combobox(add_passenger_window, values=["Economy", "VIP"], font=("Helvetica", 12))
    class_dropdown.set("Select Class")  # Default value
    class_dropdown.pack(pady=10)

    # Function to handle Save
    def save_passenger():
        name = passenger_name_entry.get()
        ticket_number = ticket_number_entry.get()
        seat = seat_dropdown.get()
        passenger_class = class_dropdown.get()
        flight_id = flight_dropdown.get()

        new_passenger = {
            "name": name,
            "ticket_number": ticket_number,
            "seat": seat,
            "class": passenger_class,
            "flight_id": flight_id
        }

        # Add the new passenger to the correct flight
        for flight in flights:
            if flight['id'] == flight_id:
                flight['bookings'].append(new_passenger)
                break

        # Close the window after saving
        add_passenger_window.destroy()

    # Buttons for Save and Cancel
    button_frame = tk.Frame(add_passenger_window, bg="white")
    button_frame.pack(pady=20)

    cancel_button = tk.Button(button_frame, text="Cancel", font=("Helvetica", 12), bg="red", fg="white", width=12, command=add_passenger_window.destroy)
    cancel_button.pack(side="left", padx=10)

    save_button = tk.Button(button_frame, text="Save", font=("Helvetica", 12), bg="lightblue", fg="black", width=12, command=save_passenger)
    save_button.pack(side="left", padx=10)

    add_passenger_window.geometry("500x500")
