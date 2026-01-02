import tkinter as tk
from tkinter import ttk
import time
from add_flight_page import create_add_flight_page
from flight_scheduling_management import flights

def update_time(label):
    current_time = time.strftime("%d / %m / %Y")
    label.config(text=current_time)
    label.after(1000, update_time, label)

def create_flights_page(dashboard_frame):
    for widget in dashboard_frame.winfo_children():
        widget.destroy()

    title_label = tk.Label(dashboard_frame, text="Flights Management", font=("Helvetica", 30, "bold"), fg="#f44336")
    title_label.pack(pady=20)

    date_frame = tk.Frame(dashboard_frame, bg="white")
    date_frame.pack(pady=20)

    time_label = tk.Label(date_frame, font=("Helvetica", 16), fg="black", bg="white")
    time_label.pack(side="left", padx=10)
    update_time(time_label)

    search_frame = tk.Frame(dashboard_frame)
    search_frame.pack(pady=20)

    search_by_label = tk.Label(search_frame, text="Search by", font=("Helvetica", 12))
    search_by_label.grid(row=0, column=0, padx=10, pady=5)

    flight_id_label = tk.Label(search_frame, text="Flight ID:", font=("Helvetica", 12))
    flight_id_label.grid(row=0, column=1, padx=10, pady=5)
    flight_id_entry = tk.Entry(search_frame, font=("Helvetica", 12))
    flight_id_entry.grid(row=0, column=2, padx=10, pady=5)

    destination_label = tk.Label(search_frame, text="Destination:", font=("Helvetica", 12))
    destination_label.grid(row=0, column=3, padx=10, pady=5)
    destination_entry = tk.Entry(search_frame, font=("Helvetica", 12))
    destination_entry.grid(row=0, column=4, padx=10, pady=5)

    search_button = tk.Button(search_frame, text="Search", font=("Helvetica", 14), bg="lightblue", fg="black", command=lambda: search_flights(flight_id_entry.get(), destination_entry.get(), flight_table))
    search_button.grid(row=0, column=5, padx=10)

    add_new_flight_button = tk.Button(search_frame, text="Add New Flight", font=("Helvetica", 14), bg="lightgreen", fg="black", command=open_add_flight_page)
    add_new_flight_button.grid(row=0, column=6, padx=10)

    columns = ("Flight ID", "Destination", "Date", "Time", "Status", "Check-ins")
    flight_table = ttk.Treeview(dashboard_frame, columns=columns, show="headings")
    for col in columns:
        flight_table.heading(col, text=col)
    flight_table.pack(padx=20, pady=10)

    for flight in flights:
        flight_table.insert("", "end", values=(flight["id"], flight["destination"], flight["date"], flight["time"], flight["status"], len(flight["bookings"]), len(flight["normal_seats"]) + len(flight["vip_seats"]), "TBD"))

    return flight_table

def open_add_flight_page():
    create_add_flight_page()

def search_flights(flight_id, destination, flight_table):
    for item in flight_table.get_children():
        flight_table.delete(item)

    for flight in flights:
        if (flight_id.lower() in flight["id"].lower()) and (destination.lower() in flight["destination"].lower()):
            flight_table.insert("", "end", values=(flight["id"], flight["destination"], flight["date"], flight["time"], flight["status"], len(flight["bookings"]), len(flight["normal_seats"]) + len(flight["vip_seats"]), "TBD"))
