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

        # Buttons frame
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)

        # Add Button
        self.add_button = tk.Button(
            button_frame,
            text="Add Contact",
            width=15,
            command=self.add_contact
        )
        self.add_button.grid(row=0, column=0, padx=5, pady=5)

        # Search Button
        self.search_button = tk.Button(
            button_frame,
            text="Search by ID",
            width=15,
            command=self.search_contact
        )
        self.search_button.grid(row=0, column=1, padx=5, pady=5)

        # Update Button
        self.update_button = tk.Button(
            button_frame,
            text="Update Contact",
            width=15,
            command=self.update_contact
        )
        self.update_button.grid(row=0, column=2, padx=5, pady=5)

        # Delete Button
        self.delete_button = tk.Button(
            button_frame,
            text="Delete Contact",
            width=15,
            command=self.delete_contact
        )
        self.delete_button.grid(row=1, column=0, padx=5, pady=5)

        # Search by name button
        self.search_name_button = tk.Button(
            button_frame,
            text="Search by Name",
            width=15,
            command=self.search_by_name
        )
        self.search_name_button.grid(
            row=1, column=1, padx=5, pady=5
        )

        # Sort alphabetically button
        self.sort_button = tk.Button(
            button_frame,
            text="Sort A-Z",
            width=15,
            command=self.sort_contacts
        )
        self.sort_button.grid(
            row=1, column= 2, padx=5, pady=5
        )

        # Save Button
        self.save_button = tk.Button(
            button_frame,
            text="Save Contacts",
            width=15,
            command=self.save_contacts_to_file
        )
        self.save_button.grid(
            row=2, column=0, padx=5, pady=5
        )

        # Reload Button
        self.load_button = tk.Button(
            button_frame,
            text="Reload Contacts",
            width=15,
            command=self.reload_contacts
        )
        self.load_button.grid(
            row=2, column=1, padx=5, pady=5
        )

        # Contact List
        self.contact_list = tk.Listbox(
            self.root,
            width=85,
            height=10
        )
        self.contact_list.pack(pady=10)

        # Show all contacts button
        self.show_all_button = tk.Button(
            self.root,
            text="Show All Contacts",
            command=self.show_all_contacts
        )
        self.show_all_button.pack(pady=5)

        