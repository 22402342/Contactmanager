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
        self.phone_entry.grid(row=2, column=1, padx=10, pady=5)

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


    # Add contact
    
    def add_contact(self):

        try:
            contact_id = int(self.id_entry.get())

        except ValueError:
            messagebox.showerror(
                "Invalid ID",
                "Contact ID must be a whole number"
            )
            return

        name = self.name_entry.get().strip()
        phone = self.phone_entry.get().strip()
        email = self.email_entry.get().strip()

        if not name or not phone or not email:
            messagebox.showerror(
                "Missing Information",
                "Please fill in all contact fields."
            )
            return

        contact = Contact(
            contact_id,
            name,
            phone,
            email
        )

        added = self.manager.add_contact(contact)

        if added:
            messagebox.showinfo(
                "Success",
                "Contact added successfully!"
            )
            self.show_all_contacts()

        else:
            messagebox.showerror(
                "Duplicate ID",
                "A contact with this ID already exists."
            )


    # Search contact by ID

    def search_contact(self):

        try:
            contact_id = int(self.id_entry.get())

        except ValueError:
            messagebox.showerror(
                "Invalid ID",
                "Please enter a valid contact ID."
            )
            return

        contact = self.manager.search_by_id(contact_id)

        if contact is None:
            messagebox.showerror(
                "Not Found",
                "No contact found with this ID."
            )
            return

        self.contact_list.delete(0, tk.End)

        contact_text = (
            f"{contact.contact_id} | "
            f"{contact.name} | "
            f"{contact.phone} | "
            f"{contact.email}"
        )

        self.contact_list.insert(tk.End, contact_text)


    # Update contact

    def update_contact(self):

        try:
            contact_id = int(self.id_entry.get())

        except ValueError:
            messagebox.showerror(
                "Invalid ID",
                "Please enter a valid contact ID."
            )
            return

        name = self.name_entry.get().strip()
        phone = self.phone_entry.get().strip()
        email = self.email_entry.get().strip()

        if not name or not phone or not email:
            messagebox.showerror(
                "Missing Information",
                "Please fill in all contact fields."
            )
            return

        updated = self.manager.update_contact(
            contact_id,
            name,
            phone,
            email
        )

        if updated:
            messagebox.showinfo(
                "Success",
                "Contact updated successfully!"
            )
            self.show_all_contacts()

        else:
            messagebox.showerror(
                "Not Found",
                "No contact found with this ID."
            )


    # Delete contact

    def delete_contact(self):

        try:
            contact_id = int(self.id_entry.get())

        except ValueError:
            messagebox.showerror(
                "Invalid ID",
                "No contact found with this ID."
            ) 
            return

        contact = self.manager.search_by_id(contact_id)

        if contact is None:
            messagebox.showerror(
                "Not Found",
                "No contact found with this ID."
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Deletion",
            f"Are you sure you want to delete {contact.name}?"
        )

        if not confirm:
            return

        deleted = self.manager.delete_contact(contact_id)

        if deleted:
            messagebox.showinfo(
                "Success",
                "Contact deleted successfully!"
            )
            self.show_all_contacts()


    # Display all contacts

    def show_all_contacts(self):

        self.contact_list.delete(0, tk.END)

        for contact in self.manager.contacts.values():

            contact_text = (
                f"{contact.contact_id} | "
                f"{contact.name} | "
                f"{contact.phone} | "
                f"{contact.email}"
            )

            self.contact_list.insert(tk.END, contact_text)

    def search_by_name(self):
        name = self.name_entry.get().strip()

        if not name:
            messagebox.showerror(
                "Missing Name",
                "Please enter a name to search for."
            )
            return

        contact = self.manager.search_by_name(name)

        if contact is None:
            messagebox.showerror(
                "Not Found",
                "No contact found with this name."
            )
            return

        self.contact_list.delete(0, tk.END)

        contact_text = (
            f"{contact.contact_id} | "
            f"{contact.name} | "
            f"{contact.phone} | "
            f"{contact.email}"
        )

        self.contact_list.insert(tk.END, contact_text)


    def sort_contacts(self):
        contact_list = list(self.manager.contacts.values())

        if not contact_list:
            messagebox.showinfo(
                "No Contacts",
                "There are no contacts to sort."
            )
            return

        sorted_contacts = merge_sort(contact_list)

        self.contact_list.delete(0, tk.END)

        for contact in sorted_contacts:
            contact_text = (
                f"{contact.contact_id} | "
                f"{contact.name} | "
                f"{contact.phone} | "
                f"{contact.email}"
            )

            self.contact_list.insert(tk.END, contact_text)


    def save_contacts_to_file(self):
        try:
            save_contacts(self.manager)

        except OSError as error:
            messagebox.showerror(
                "Save Error",
                f"Could not save contacts:\n{error}"
            )
            return

        messagebox.showinfo(
            "Saved",
            "Contacts saved successfully!"
        )

    def reload_contacts(self):
        confirm = messagebox.askyesno(
            "Reload Contacts",
            "Reload saved contacts? Unsaved changes will be lost."
        )

        if not confirm:
            return

        new_manager = ContactManager()

        loaded = load_contacts(new_manager)

        if not loaded:
            messagebox.showerror(
                "Load Error",
                "No valid saved contacts file could be loaded."
            )
            return

        self.manager = new_manager

        self.show_all_contacts()

        messagebox.showinfo(
            "Loaded",
            "Saved contacts loaded successfully!"
        )

        