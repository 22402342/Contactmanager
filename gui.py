import tkinter as tk
from tkinter import messagebox
from contact import Contact
from contact_manager import ContactManager
from sorting import merge_sort
from storage import save_contacts, load_contacts

# Creating class for gui interface.

class ContactManagerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Contact Manager")
        self.root.geometry("750x550")

        self.manager = ContactManager()

        load_contacts(self.manager)

        self.create_widgets()

        self.show_all_contacts()

    def create_widgets(self):

        # Application title
        title = tk.Label(
            self.root,
            text="Contact Manager",
            font=("Arial", 20, "bold")
        )
        title.pack(pady=15)

        # Create input form
        form_frame = tk.Frame(self.root)
        form_frame.pack(pady=10)

        # Contact ID
        tk.Label(form_frame, text="Contact ID:").grid(
            row=0, column=0, padx=10, pady=5
        )

        self.id_entry = tk.Entry(form_frame)
        self.id_entry.grid(row=0, column=1, padx=10, pady=5)

        # Name
        tk.Label(form_frame, text="Name:").grid(
            row=1, column=0, padx=10, pady=5
        )

        self.name_entry = tk.Entry(form_frame)
        self.name_entry.grid(row=1, column=1, padx=10, pady=5)

        # Phone
        tk.Label(form_frame, text="Phone:").grid(
            row=2, column=0, padx=10, pady=5
        )

        self.phone_entry = tk.Entry(form_frame)
        self.name_entry.grid(row=2, column=1, padx=10, pady=5)

        # Email
        tk.Label(form_frame, text="Email:").grid(
            row=3, column=0, padx=10, pady=5
        )

        self.email_entry = tk.Entry(form_frame)
        self.email_entry.grid(row=3, column=1, padx=10, pady=5)


        