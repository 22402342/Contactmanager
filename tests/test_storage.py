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
    