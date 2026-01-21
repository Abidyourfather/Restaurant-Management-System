# Import tkinter for GUI and ttk for imporved widgets
import tkinter as tk 
from tkinter import ttk, messagebox

# Define the RestaurantOrderManagement class
class RestaurantOrderManagement:
    # Initialize the application 
    def __init__(self,root):
        self.root = root # The main window of the app
        self.root.title("Restaurant Management App") # Set the title of the window
        # A dictionary to store the menu items and their pricea
        self.menu_items = {
            "FRIES MEAL": 2,
            "LUNCH MEAL": 2,
            "BURGER MEAL": 3,
            "PIZZA MEAL" : 4,
            "CHEESE BURGER": 2.5,
            "DRINKS": 1
        }

        self.exchange_rate = 50 # Exchange rate for currency conversion 

        self.setup_background(root) # Set up the bg image
        # Create a frame to hold the widgets
        frame = ttk.Frame(root)
        frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER) # Center the frame

        # Heading label
        ttk.label(
            frame,
            text="Restaurant Order Management",
            font=("Arial", 20, "bold")
        ).grid(row=0, columnspan=3, padx=10, pady=10)

        # Dictonaries to store labels and entry references
        self.menu_labels = {}
        self.menu_quantities = {}

        # Create label and entry widgets for each menu item
        for i, (item,price) in enumerate(self.menu_items.items(), start=1):
            label = ttk.Label(
                frame,
                text=f"{ite} (${price}):",
                font=("Arial", 12)
            )
            label.grid(row=i, padx=10, pady=5)
            self.menu_labels[item] = label

            quantity_entry = ttk.Entry(frame,width=5)
            quantity_entry.grid(row=i, column=1, padx=10, pady=5)
            self.menu_quantities[item] = quantity_entry