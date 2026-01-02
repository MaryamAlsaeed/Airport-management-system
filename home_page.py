import tkinter as tk
from tkinter import PhotoImage
from tkinter import ttk
from flight_scheduling_management import flights

def create_home_page(root):
    main_frame = tk.Frame(root, bg="white")
    main_frame.pack(side="left", fill="both", expand=True)

    bg_img = PhotoImage(file=r"C:\Users\maria\OneDrive\Documents\university\Airplane\GUI\images\BG Plane photo.png")
    bg_label = tk.Label(main_frame, image=bg_img, bg="white")
    bg_label.image = bg_img  
    bg_label.place(x=0, y=0, relwidth=1, relheight=1)

    title_label = tk.Label(main_frame, text="AMIS Airport", font=("Helvetica", 36, "bold"), fg="red", bg="white")
    title_label.pack(pady=(30, 50)) 

    table_frame = tk.Frame(main_frame, bg="white")
    table_frame.pack(pady=(20, 50))

    columns = ("Flight ID", "Destination", "Time", "Check-ins")
    flights_table = ttk.Treeview(table_frame, columns=columns, show="headings")  

    for col in columns:
        flights_table.heading(col, text=col)
        flights_table.column(col, width=150, anchor="center")

    for flight in flights:
        flights_table.insert("", "end", values=(flight["id"], flight["destination"], flight["time"], len(flight["bookings"])))

    flights_table.pack()
