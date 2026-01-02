import tkinter as tk
from sidebar import create_sidebar 
from home_page import create_home_page

root = tk.Tk()
root.title("AMIS Airport")
root.geometry("1200x800")

create_sidebar(root)

root.content_frame = tk.Frame(root, bg="white")
root.content_frame.pack(side="left", fill="both", expand=True)

root.mainloop()

