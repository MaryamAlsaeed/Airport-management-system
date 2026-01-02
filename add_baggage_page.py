import tkinter as tk
from tkinter import messagebox
from Baggage import add_baggage  # تأكد من أنك استوردت الدالة المناسبة من tickets_code.py

# Function to open the Add New Baggage page
def open_add_baggage_page():
    add_baggage_window = tk.Toplevel()
    add_baggage_window.title("Add New Baggage")
    add_baggage_window.geometry("400x400")

    # Baggage fields (for example)
    baggage_label = tk.Label(add_baggage_window, text="Passenger Name:", font=("Helvetica", 12))
    baggage_label.pack(pady=10)
    baggage_name_entry = tk.Entry(add_baggage_window, font=("Helvetica", 12))
    baggage_name_entry.pack(pady=10)

    tag_id_label = tk.Label(add_baggage_window, text="Tag ID:", font=("Helvetica", 12))
    tag_id_label.pack(pady=10)
    tag_id_entry = tk.Entry(add_baggage_window, font=("Helvetica", 12))
    tag_id_entry.pack(pady=10)

    weight_label = tk.Label(add_baggage_window, text="Weight:", font=("Helvetica", 12))
    weight_label.pack(pady=10)
    weight_entry = tk.Entry(add_baggage_window, font=("Helvetica", 12))
    weight_entry.pack(pady=10)

    # Save Button to add baggage
    def save_baggage():
        passenger = baggage_name_entry.get()
        tag_id = tag_id_entry.get()
        weight = weight_entry.get()
        add_baggage(passenger, tag_id, weight)  # Add baggage to queue
        add_baggage_window.destroy()  # Close the window
        messagebox.showinfo("Baggage Added", f"Baggage for {passenger} has been added.")  # Show confirmation

    save_button = tk.Button(add_baggage_window, text="Save", font=("Helvetica", 14), bg="lightblue", fg="black", command=save_baggage)
    save_button.pack(pady=20)
