import unittest
import tempfile
import os
import json

from contact import Contact
from contact_manager import ContactManager
from storage import save_contacts, load_contacts


class TestStorage(unittest.TestCase):

    # Create a temp JSON file and a 
    # fresh Contact Manager for each
    # test.

    def setUp(self):
        self.temp_folder = tempfile.TemporaryDirectory()
        
        self.filename = os.path.join(
            self.temp_folder.name, "test_contacts.json"
        )

        self.manager = ContactManager()

    # Remove the temp folder and
    # files after each test.
    
    def tearDown(self):
        self.temp_folder.cleanup()

    # Test that a saved contact cam
    # be loaded into a new manager.

    def test_save_and_load(self):
        alice = Contact(
            101, "Alice", "07111111111", "alice@example.com"
        )

        self.manager.add_contact(alice)
        save_contacts(self.manager, self.filename)

        new_manager = ContactManager()
        result = load_contacts(new_manager, self.filename)

        self.assertTrue(result)
        self.assertEqual(
            new_manager.search_by_id(101).name,
            "Alice"
        )

    # Test that saving an empty manager
    # creates an empty json list.

    def test_empty_manager(self):
        save_contacts(self.manager, self.filename)

        with open(self.filename, "r", encoding="utf-8") as file:
            data = json.load(file)

        self.assertEqual(data, [])

    # Test that loading a missing file
    # returns false.

    def test_missing_file(self):
        result = load_contacts(self.manager, self.filename)

        self.assertFalse(result)
        self.assertEqual(len(self.manager.contacts), 0)

    # Test that a null contact record is
    # rejected without crashing.

    def test_null_record(self):
        with open(self.filename, "w", encoding="utf-8") as file:
            json.dump([None], file)

        result = load_contacts(self.manager, self.filename)

        self.assertFalse(result)
        self.assertEqual(len(self.manager.contacts), 0)

    # Test that a contact ID larger
    # than 65 bits can be saved and
    # loaded.

    def test_large_integer(self):
        large_id = 2 ** 70

        contact = Contact(
            large_id, "Large ID", "07111111111", "large@example.com"
        )

        self.manager.add_contact(contact)
        save_contacts(self.manager, self.filename)

        new_manager = ContactManager()
        result = load_contacts(new_manager, self.filename)

        self.assertTrue(result)
        self.assertEqual(
            new_manager.search_by_id(large_id).contact_id,
            large_id
        )

if __name__ == "__main__":
    unittest.main()

    