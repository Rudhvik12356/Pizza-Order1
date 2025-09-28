import tkinter as tk
from tkinter import ttk, Label, Radiobutton, Button, StringVar, Frame
import pyautogui  

screen_width, screen_height = pyautogui.size()

screen = tk.Tk()
screen.title("Ice Cream App")

screen.geometry(f"{screen_width}x{screen_height}")
screen.configure(bg="white")

title_label = Label(screen, text="Welcome to Ice Cream Shop", font=("Helvetica", 20, "bold"), bg="white")
title_label.pack(pady=30)

frame1 = Frame(screen, bg="white")
frame1.pack(pady=20)

Label(frame1, text="Select Flavor:", bg="white", font=("Arial", 14)).grid(row=0, column=0, padx=20, pady=10, sticky="w")
flavor_options = ["Vanilla", "Chocolate", "Strawberry", "Mint", "Butterscotch"]
flavor_combo = ttk.Combobox(frame1, values=flavor_options, state="readonly", font=("Arial", 12), width=20)
flavor_combo.current(0)
flavor_combo.grid(row=0, column=1, padx=20)

Label(frame1, text="Enter Quantity:", bg="white", font=("Arial", 14)).grid(row=1, column=0, padx=20, pady=10, sticky="w")
qty_options = list(range(1, 11))
qty_combo = ttk.Combobox(frame1, values=qty_options, state="readonly", font=("Arial", 12), width=20)
qty_combo.current(0)
qty_combo.grid(row=1, column=1, padx=20)

container_var = StringVar(value="Cup")

container_frame = Frame(screen, bg="white")
container_frame.pack(pady=20)

Label(container_frame, text="Container:", bg="white", font=("Arial", 14)).grid(row=0, column=0, padx=20)
Radiobutton(container_frame, text="Cup", variable=container_var, value="Cup", bg="white", font=("Arial", 12)).grid(row=0, column=1, padx=10)
Radiobutton(container_frame, text="Cone", variable=container_var, value="Cone", bg="white", font=("Arial", 12)).grid(row=0, column=2, padx=10)

result_label = Label(screen, text="", fg="blue", bg="white", font=("Arial", 14, "bold"))
result_label.pack(pady=30)

def place_order():
    flavor = flavor_combo.get()
    qty = qty_combo.get()
    container = container_var.get()
    result_label.config(text=f"You ordered {qty} {flavor} Ice Cream(s) in {container}(s)")

order_button = Button(screen, text="Place Order", command=place_order, font=("Arial", 14), bg="#47AE4A", fg="white", padx=20, pady=5)
order_button.pack()

screen.mainloop()
