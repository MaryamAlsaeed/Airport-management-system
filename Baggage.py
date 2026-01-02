import tkinter as tk
from tkinter import messagebox
from collections import deque

baggage_queue = deque()
cargo_stack = []

def get_baggage():
    return list(baggage_queue)

def add_baggage(passenger, tag_id, weight):
    try:
        weight = float(weight)
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter a valid number for weight.")
        return

    if weight > 40:
        messagebox.showerror("Weight Limit Exceeded", "Baggage weight cannot exceed 40 kg.")
        return

    baggage = {
        "passenger": passenger,
        "tag_id": tag_id,
        "weight": weight
    }
    baggage_queue.append(baggage)
    messagebox.showinfo("Baggage Added", f"Baggage for {passenger} has been added.")

def get_cargo():
    return cargo_stack

def add_cargo(cargo_id, cargo_type, weight):
    if weight > 40:
        messagebox.showerror("Weight Limit Exceeded", "Cargo weight cannot exceed 40 kg.")
        return

    cargo = {
        "cargo_id": cargo_id,
        "type": cargo_type,
        "weight": weight
    }
    cargo_stack.append(cargo)
    messagebox.showinfo("Cargo Added", f"Cargo {cargo_id} of type {cargo_type} with weight {weight} kg has been added.")
