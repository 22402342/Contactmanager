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