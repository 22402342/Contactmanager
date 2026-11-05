class ContactManager:
    def __init__(self):
        self.contacts = {}

    
    
    # Adding new contat to dictionry, also
    # checking if id isnt already exsiting.
    # Contact object stored using ID as key.
    
    def add_contact(self, contact):
        if contact.contact_id in self.contacts:
            return False

        self.contacts[contact.contact_id] = contact
        return True
    

    # Displaying details of current stored
    # contacts, and if dictionary is empty,
    # message disp;ayed.

    def display_contacts(self):
        if not self.contacts:
            print("no contacts found.")
            return

        for contact in self.contacts.values():
            print("ID:", contact.contact_id)
            print("Name:", contact.name)
            print("Phone:", contact.phone)
            print("Email:", contact.email)


    # Search a contact using its ID. 
    
    def search_by_id(self, contact_id):
        return self.contacts.get(contact_id)

    