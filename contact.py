# The contact class represents an individual 
# contact and stores their personal information.
# Constructor initialises a new contact object
# with ID and details.

class Contact:
    def __init__(self, contact_id, name, phone, email):
        self.contact_id = contact_id
        self.name = name
        self.phone = phone
        self.email = email 