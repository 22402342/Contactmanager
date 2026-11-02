# The contact class represents an individual 
# contact and stores their persoanl infornation.
# Constructor initialises a new contact object
# with unique ID and details.

class Contact:
    def __init__(self, contact_id, name, phone, email):
        self.contact_id = contact_id
        self.name = name
        self.phone = phone
        self.email = email 