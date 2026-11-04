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

    