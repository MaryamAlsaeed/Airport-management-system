import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from flight_scheduling_management import flights
from tickets_code import get_flight_passengers, loadCheckinQueue, checked_in_passenger, cancel_last_checkin 

def create_check_in_page(frame):
    title_label = tk.Label(frame, text="Passenger Check-in", font=("Helvetica", 36, "bold"), fg="red", bg="white")
    title_label.pack(pady=30)

    control_frame = tk.Frame(frame, bg="white")
    control_frame.pack(pady=10)

    flight_dropdown = ttk.Combobox(control_frame, values=[], font=("Helvetica", 12), state="readonly")
    flight_dropdown.set("Select Flight")
    
    flight_ids = [flight["id"] for flight in flights]
    flight_dropdown["values"] = flight_ids
    flight_dropdown.pack(side="left", padx=10, ipadx=5)

    search_label = tk.Label(control_frame, text="Search by Name or Seat:", font=("Helvetica", 12))
    search_label.pack(side="left", padx=10, ipadx=5)
    search_entry = tk.Entry(control_frame, font=("Helvetica", 12))
    search_entry.pack(side="left", padx=10, ipadx=5)

    columns = ("Name", "Ticket Number", "Seat", "Class")
    passenger_treeview = ttk.Treeview(frame, columns=columns, show="headings", height=20)

    for col in columns:
        passenger_treeview.heading(col, text=col)
        passenger_treeview.column(col, width=200, anchor="center")

    passenger_treeview.pack(pady=30)

    def update_table(event=None):
        flight_id = flight_dropdown.get()

        loadCheckinQueue(flight_id)
        
        passengers = []
        for flight in flights:
            if flight["id"] == flight_id:
                passengers = flight["bookings"]
                break
        
        for row in passenger_treeview.get_children():
            passenger_treeview.delete(row)
        
        if passengers:
            for passenger in passengers:
                name = passenger.get("name", "Unknown Name")
                ticket = passenger.get("ticket", "Unknown Ticket")
                seat = passenger.get("seat", "Unknown Seat")
                seat_type = "Normal" if seat in flight["normal_seats"] else "VIP"

                passenger_treeview.insert("", "end", values=(name, ticket, seat, seat_type))
        else:
            messagebox.showinfo("Info", "No passengers found for this flight.")

    flight_dropdown.bind("<<ComboboxSelected>>", update_table)

    def process_check_in():
        result = checked_in_passenger()
        messagebox.showinfo("Check-in Result", result)

    check_in_button = tk.Button(control_frame, text="Check-in Passenger", font=("Helvetica", 12), command=process_check_in)
    check_in_button.pack(side="left", padx=10, ipadx=5)

    def cancel_check_in():
        result = cancel_last_checkin()
        messagebox.showinfo("Cancel Check-in", result)
        update_table()

    cancel_button = tk.Button(control_frame, text="Cancel Last Check-in", font=("Helvetica", 12), command=cancel_check_in)
    cancel_button.pack(side="left", padx=10, ipadx=5)
