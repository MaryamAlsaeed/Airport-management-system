import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from add_baggage_page import open_add_baggage_page  # استيراد دالة فتح نافذة إضافة الأمتعة
from add_cargo_page import open_add_cargo_page  # استيراد دالة فتح نافذة إضافة الشحن

# Function to create the Baggage & Cargo Management page
def create_baggage_cargo_page(root):

    # Create the main frame for the content
    main_frame = tk.Frame(root, bg="white")
    main_frame.pack(side="left", fill="both", expand=True)

    # Title label
    title_label = tk.Label(main_frame, text="Baggage & Cargo Management", font=("Helvetica", 36, "bold"), fg="red", bg="white")
    title_label.pack(pady=30)

    # Create two frames inside main_frame for Baggage and Cargo sections
    frame_baggage = tk.Frame(main_frame)
    frame_baggage.pack(side="left", padx=20, fill="y")

    frame_cargo = tk.Frame(main_frame)
    frame_cargo.pack(side="left", padx=20, fill="y")

    # Baggage Section label
    baggage_label = tk.Label(frame_baggage, text="Baggage Section", font=("Helvetica", 18, "bold"), fg="blue", bg="white")
    baggage_label.pack(pady=20)

    # Table for Baggage Section
    baggage_columns = ("Passenger", "Tag ID", "Weight")
    baggage_table = ttk.Treeview(frame_baggage, columns=baggage_columns, show="headings", height=5)

    # Set column headings for Baggage table
    for col in baggage_columns:
        baggage_table.heading(col, text=col)
        baggage_table.column(col, width=150, anchor="center")

    # Insert the baggage data (empty initially)
    baggage_table.pack(pady=20)

    # Cargo Section label
    cargo_label = tk.Label(frame_cargo, text="Cargo Section", font=("Helvetica", 18, "bold"), fg="blue", bg="white")
    cargo_label.pack(pady=20)

    # Table for Cargo Section
    cargo_columns = ("Type", "Cargo ID")
    cargo_table = ttk.Treeview(frame_cargo, columns=cargo_columns, show="headings", height=5)

    # Set column headings for Cargo table
    for col in cargo_columns:
        cargo_table.heading(col, text=col)
        cargo_table.column(col, width=150, anchor="center")

    # Insert the cargo data (empty initially)
    cargo_table.pack(pady=20)

    # Add New Baggage button
    add_baggage_button = tk.Button(main_frame, text="Add New Baggage", font=("Helvetica", 14), bg="lightgreen", fg="black", command=open_add_baggage_page)
    add_baggage_button.pack(pady=10)

    # Add New Cargo button
    add_cargo_button = tk.Button(main_frame, text="Add New Cargo", font=("Helvetica", 14), bg="lightblue", fg="black", command=open_add_cargo_page)
    add_cargo_button.pack(pady=10)
