import tkinter as tk
from tkinter import ttk



window = tk.Tk()
window.geometry("600x600")
window.configure(bg = "white")
window.title("Book your Flight")


destination_label = tk.Label(window, text = "Select your destination:", bg = "white", fg = "black")
destination_label.pack(pady = 10)

destination = ttk.Combobox(window, values = ["New York", "Paris", "Hong Kong", "Athens"], state = "readonly", width = 15)
destination.pack(pady = 10)


eco_var = tk.IntVar(value = 0)
business_var = tk.IntVar(value = 200)
first_var = tk.IntVar(value = 400)


economy_button = ttk.Radiobutton(window, text = "Economy (No extra cost)", variable = eco_var, value = 0)
economy_button.pack(pady = 5)

business_button = ttk.Radiobutton(window, text = "Business Class (+200)", variable = business_var, value = 200)
business_button.pack(pady = 5)

first_button = ttk.Radiobutton(window, text = "First Class (+400)", variable = first_var, value = 400)
first_button.pack(pady = 5)







window.mainloop()