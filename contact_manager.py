from sorting import merge_sort

class ContactManager:
    def __init__(self):
        self.contacts = {}

    
    
    # Adding new contat to dictionry, also
    # checking if it isnt already exsiting.
    # Contact object stored using ID as key.
    
    def add_contact(self, contact):
        if contact.contact_id in self.contacts:
            return False

        self.contacts[contact.contact_id] = contact
        return True
    

    # Displaying details of current stored
    # contacts, and if dictionary is empty,
    # message displayed.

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



    # Search a contact by comparing each
    # stored name without regard to
    # upper or lower case.

    def search_by_name(self, name):
        for contact in self.contacts.values():
            if contact.name.lower() == name.lower():
                return contact
        return None


    # Update current conacts details by ID,
    # and if contact not found, return
    # false.

    def update_contact(self, contact_id, name, phone, email):
        contact = self.search_by_id(contact_id)
        if contact is None:
            return False
        contact.name = name
        contact.phone = phone
        contact.email = email 
        return True



    
    # Delete contact via ID from
    # dictionary and retrun false if
    # contact isnt their.

    def delete_contact(self, contact_id):
        if contact_id not in self.contacts:
            return False
        del self.contacts[contact_id]
        return True 


    # Displaying contacts alphabetically
    # via merge sort, and if there isnt
    # any, mesage displayes.

    def display_sorted_contacts(self):
        if not self.contacts:
            print("no contacts found.")
            return
        contact_list = list(self.contacts.values())
        sorted_contacts = merge_sort(contact_list)
        for contact in sorted_contacts:
            print("ID:", contact.contact_id)
            print("Name:", contact.name)
            print("Phone:", contact.phone)
            print("Email:", contact.email)
    