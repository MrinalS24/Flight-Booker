import tkinter as tk
from tkinter import ttk
from tkinter import messagebox


def check_price():
    flight_class = class_var.get()
    destination = destination_entry.get()
    if destination == "New York":
        price = 600
    if destination == "Paris":
        price = 300
    if destination == "Hong Kong":
        price = 800
    if destination == "Athens":
        price = 400
    
    price += int(flight_class)
    message = f"The price is {price}"
    messagebox.showinfo("Price", message)
    
    
    



window = tk.Tk()
window.geometry("600x600")
window.configure(bg = "white")
window.title("Book your Flight")


destination_label = tk.Label(window, text = "Select your destination:", bg = "white", fg = "black")
destination_label.pack(pady = 10)

destination_entry = ttk.Combobox(window, values = ["New York", "Paris", "Hong Kong", "Athens"], state = "readonly", width = 15)
destination_entry.pack(pady = 10)

class_var = tk.IntVar(value = 0)

eco_var = tk.BooleanVar(value = False)
business_var = tk.BooleanVar(value = False)
first_var = tk.BooleanVar(value = False)



economy_button = ttk.Radiobutton(window, text = "Economy (No extra cost)", variable = class_var, value = 0)
economy_button.pack(pady = 5)

business_button = ttk.Radiobutton(window, text = "Business Class (+200)", variable = class_var, value = 200)
business_button.pack(pady = 5)

first_button = ttk.Radiobutton(window, text = "First Class (+400)", variable = class_var, value = 400)
first_button.pack(pady = 5)


submit = tk.Button(window, text = "Submit", command = check_price)
submit.pack(pady =5)





window.mainloop()
