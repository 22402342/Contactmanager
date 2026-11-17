import json
import os
from contact import Contact


# This saves all contats from Contact
# Managwer into JSON file.

def save_contacts(manager, filename="contacts.json"):
    contacts_data = []
    for contact in manager.contacts.values():
        contact_data = {
            "contact_id": contact.contact_id,
            "name": contact.name,
            "phone": contact.phone,
            "email": contact.email
        }
        contacts_data.append(contact_data)
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(contacts_data, file, indent=4)


# Load previously saved contacts from
# a JDON file, return false if file is
# missing or contains invslid data.

def load_contacts(manager, filename="contacts.json"):
    if not os.path.exists(filename):
        return False
    try:
        with open(filename, "r", encoding="utf-8") as file:
            contacts_data = json.load(file)
    except (OSError, json.JSONDecodeError):
        return False
    if not isinstance(contacts_data, list):
        return False
    try:
        loaded_contacts = []
        for contact_data in contacts_data:
            contact = Contact(
                contact_data["contact_id"],
                contact_data["name"],
                contact_data["phone"],
                contact_data["email"]
            )
            loaded_contacts.append(contact)
    except (KeyError, TypeError, ValueError):
        return False
    for contact in loaded_contacts:
        manager.add_contact(contact)
    return True


    