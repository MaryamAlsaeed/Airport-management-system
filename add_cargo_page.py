import tkinter as tk
from tkinter import messagebox
from Baggage import add_cargo  # تأكد من أنك استوردت الدالة المناسبة من tickets_code.py

# Function to open the Add New Cargo page
def open_add_cargo_page():
    add_cargo_window = tk.Toplevel()
    add_cargo_window.title("Add New Cargo")
    add_cargo_window.geometry("400x400")

    # Cargo fields (for example)
    cargo_label = tk.Label(add_cargo_window, text="Cargo Type:", font=("Helvetica", 12))
    cargo_label.pack(pady=10)
    cargo_type_entry = tk.Entry(add_cargo_window, font=("Helvetica", 12))
    cargo_type_entry.pack(pady=10)

    cargo_id_label = tk.Label(add_cargo_window, text="Cargo ID:", font=("Helvetica", 12))
    cargo_id_label.pack(pady=10)
    cargo_id_entry = tk.Entry(add_cargo_window, font=("Helvetica", 12))
    cargo_id_entry.pack(pady=10)

    weight_label = tk.Label(add_cargo_window, text="Weight (kg):", font=("Helvetica", 12))
    weight_label.pack(pady=10)
    weight_entry = tk.Entry(add_cargo_window, font=("Helvetica", 12))
    weight_entry.pack(pady=10)

    # Save Button to add cargo
    def save_cargo():
        cargo_type = cargo_type_entry.get()
        cargo_id = cargo_id_entry.get()
        weight = weight_entry.get()

        # Check if weight is valid (a number)
        try:
            weight = float(weight)  # Convert the weight to a float
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid number for weight.")
            return  # Exit if weight is not a valid number

        add_cargo(cargo_id, cargo_type, weight)  # Add cargo to stack
        add_cargo_window.destroy()  # Close the window
        messagebox.showinfo("Cargo Added", f"Cargo {cargo_id} of type {cargo_type} with weight {weight} kg has been added.")  # Show confirmation

    save_button = tk.Button(add_cargo_window, text="Save", font=("Helvetica", 14), bg="lightblue", fg="black", command=save_cargo)
    save_button.pack(pady=20)
