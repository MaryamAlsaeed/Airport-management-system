import tkinter as tk
from tkinter import ttk
from add_passenger_page import create_add_passenger_page  
from flight_scheduling_management import flights, search_flights, get_available_seats

def create_booking_page(root):
    main_frame = tk.Frame(root, bg="white")
    main_frame.pack(side="left", fill="both", expand=True)

    title_label = tk.Label(main_frame, text="Book Flights", font=("Helvetica", 36, "bold"), fg="red", bg="white")
    title_label.pack(pady=30)

    search_frame = tk.Frame(main_frame)
    search_frame.pack(pady=20)

    destination_label = tk.Label(search_frame, text="Destination:", font=("Helvetica", 12))
    destination_label.grid(row=0, column=0, padx=10, pady=5)
    destination_entry = tk.Entry(search_frame, font=("Helvetica", 12))
    destination_entry.grid(row=0, column=1, padx=10, pady=5)

    time_label = tk.Label(search_frame, text="Time:", font=("Helvetica", 12))
    time_label.grid(row=0, column=2, padx=10, pady=5)
    time_entry = tk.Entry(search_frame, font=("Helvetica", 12))
    time_entry.grid(row=0, column=3, padx=10, pady=5)

    button_frame = tk.Frame(main_frame, bg="white")
    button_frame.pack(pady=10)

    def search_flights_action():
        destination = destination_entry.get()
        time = time_entry.get()
        
        if destination and time:
            search_results = search_flights((destination, time), search_type="both")
        elif destination:
            search_results = search_flights(destination, search_type="destination")
        elif time:
            search_results = search_flights(time, search_type="time")
        else:
            search_results = []
        
        for row in flight_table.get_children():
            flight_table.delete(row)

        if search_results and search_results != "Flight not found." and search_results != "Invalid search type.":
            for flight in search_results:
                available_seats = get_available_seats(flight["id"])
                flight_table.insert("", "end", values=(flight["id"], flight["destination"], flight["time"], available_seats))
        else:
            print("No flights found for the search criteria.")

    search_button = tk.Button(button_frame, text="Search", font=("Helvetica", 14), bg="lightblue", fg="black", command=search_flights_action)
    search_button.pack(side="left", padx=10)

    add_passenger_button = tk.Button(button_frame, text="Add New Passenger", font=("Helvetica", 12), bg="#2B67B6", fg="white", relief="flat", command=create_add_passenger_page)
    add_passenger_button.pack(side="left", padx=10)

    columns = ("Flight ID", "Destination", "Scheduled Time", "Availability seats")
    flight_table = ttk.Treeview(main_frame, columns=columns, show="headings", height=20)

    for col in columns:
        flight_table.heading(col, text=col)
    flight_table.pack(padx=20, pady=10)

    for flight in flights:
        available_seats = get_available_seats(flight["id"])
        flight_table.insert("", "end", values=(flight["id"], flight["destination"], flight["time"], available_seats))

    booking_form_frame = tk.Frame(main_frame)
    booking_form_frame.pack(pady=20)
