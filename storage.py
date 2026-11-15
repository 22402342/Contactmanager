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