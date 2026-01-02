import tkinter as tk
from tkinter import PhotoImage
from home_page import create_home_page
from flights_page import create_flights_page
from check_in_page import create_check_in_page
from booking_page import create_booking_page
from baggage_cargo_page import create_baggage_cargo_page 

def create_sidebar(root):
    sidebar = tk.Frame(root, bg="#2e3b4e", width=250, height=800, relief="sunken")
    sidebar.pack(side="left", fill="y", anchor="nw")
    
    logo_img = PhotoImage(file=r"C:\Users\maria\OneDrive\Documents\university\Airplane\GUI\images\image 2.png")
    logo_label =tk.Label(sidebar, image=logo_img, bg="#2e3b4e")
    logo_label.image = logo_img
    logo_label.pack(pady=20)

    home_button = tk.Button(sidebar, text="Home", font=("Helvetica", 14), bg="#2e3b4e", fg="white", anchor="w", command=lambda: show_home_page(root))
    home_button.pack(fill="x", padx=20, pady=10)

    flights_button = tk.Button(sidebar, text="Flights", font=("Helvetica", 14), bg="#2e3b4e", fg="white", anchor="w", command=lambda: show_flights_page(root))
    flights_button.pack(fill="x", padx=20, pady=10)

    check_in_button = tk.Button(sidebar, text="Check-In", font=("Helvetica", 14), bg="#2e3b4e", fg="white", anchor="w", command=lambda: show_check_in_page(root))
    check_in_button.pack(fill="x", padx=20, pady=10)

    booking_button = tk.Button(sidebar, text="Booking", font=("Helvetica", 14), bg="#2e3b4e", fg="white", anchor="w", command=lambda: show_booking_page(root))
    booking_button.pack(fill="x", padx=20, pady=10)

    baggage_button = tk.Button(sidebar, text="Baggage", font=("Helvetica", 14), bg="#2e3b4e", fg="white", anchor="w", command=lambda: show_baggage_page(root))
    baggage_button.pack(fill="x", padx=20, pady=10)

def show_home_page(root):
    for widget in root.content_frame.winfo_children():
        widget.destroy()
    create_home_page(root.content_frame)

def show_flights_page(root):
    for widget in root.content_frame.winfo_children():
        widget.destroy()
    create_flights_page(root.content_frame)

def show_check_in_page(root):
    for widget in root.content_frame.winfo_children():
        widget.destroy()
    create_check_in_page(root.content_frame)

def show_booking_page(root):
    for widget in root.content_frame.winfo_children():
        widget.destroy()
    create_booking_page(root.content_frame)

def show_baggage_page(root):
    for widget in root.content_frame.winfo_children():
        widget.destroy()
    create_baggage_cargo_page(root.content_frame)

root = tk.Tk()
root.title("AMIS Airport")

create_sidebar(root)

root.content_frame = tk.Frame(root, bg="white")
root.content_frame.pack(side="left", fill="both", expand=True)

show_home_page(root)

root.mainloop()
