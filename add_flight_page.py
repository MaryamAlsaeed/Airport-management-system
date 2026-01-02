import tkinter as tk
from tkinter import ttk
from flight_scheduling_management import flights 

def create_add_flight_page():
    add_flight_window = tk.Toplevel()
    add_flight_window.title("Add New Flight")
    add_flight_window.geometry("400x400")

    flight_id_label = tk.Label(add_flight_window, text="Flight ID:", font=("Helvetica", 12))
    flight_id_label.pack(pady=10)
    flight_id_entry = tk.Entry(add_flight_window, font=("Helvetica", 12))
    flight_id_entry.pack(pady=10)

    destination_label = tk.Label(add_flight_window, text="Destination:", font=("Helvetica", 12))
    destination_label.pack(pady=10)
    destination_options = ["Select Destination", "New York", "London", "Tokyo", "Paris", "Dubai"]
    destination_dropdown = ttk.Combobox(add_flight_window, values=destination_options, font=("Helvetica", 12), state="readonly")
    destination_dropdown.set(destination_options[0])  
    destination_dropdown.pack(pady=10)

    date_label = tk.Label(add_flight_window, text="Date:", font=("Helvetica", 12))
    date_label.pack(pady=10)
    date_options = ["Select Date", "2025-02-01", "2025-02-02", "2025-02-03", "2025-02-04"]
    date_dropdown = ttk.Combobox(add_flight_window, values=date_options, font=("Helvetica", 12), state="readonly")
    date_dropdown.set(date_options[0])  
    date_dropdown.pack(pady=10)

    time_label = tk.Label(add_flight_window, text="Time:", font=("Helvetica", 12))
    time_label.pack(pady=10)
    time_options = ["Select Time", "10:00 AM", "12:00 PM", "02:00 PM", "04:00 PM", "06:00 PM"]
    time_dropdown = ttk.Combobox(add_flight_window, values=time_options, font=("Helvetica", 12), state="readonly")
    time_dropdown.set(time_options[0])  
    time_dropdown.pack(pady=10)

    status_label = tk.Label(add_flight_window, text="Status:", font=("Helvetica", 12))
    status_label.pack(pady=10)
    status_options = ["Select Status", "On Time", "Delayed", "Boarding"]
    status_dropdown = ttk.Combobox(add_flight_window, values=status_options, font=("Helvetica", 12), state="readonly")
    status_dropdown.set(status_options[0])  
    status_dropdown.pack(pady=10)

    button_frame = tk.Frame(add_flight_window, bg="white")
    button_frame.pack(pady=20)

    def save_flight():
        flight_id = flight_id_entry.get()
        destination = destination_dropdown.get()
        date = date_dropdown.get()
        time = time_dropdown.get()
        status = status_dropdown.get()

        new_flight = {
            "id": flight_id,
            "destination": destination,
            "date": date,
            "time": time,
            "status": status,
            "normal_seats": list(range(1, 31)),
            "vip_seats": list(range(31, 41)),
            "bookings": []
        }
        flights.append(new_flight)
        add_flight_window.destroy()  
    save_button = tk.Button(button_frame, text="Save", font=("Helvetica", 14), bg="lightblue", fg="black", command=save_flight)
    save_button.pack(side="left", padx=10)

    cancel_button = tk.Button(button_frame, text="Cancel", font=("Helvetica", 14), bg="lightcoral", fg="black", command=add_flight_window.destroy)
    cancel_button.pack(side="left", padx=10)
