import unittest
from contact import Contact
from contact_manager import ContactManager


class TestContactManager(unittest.TestCase):


    # Create a fresh Contact Manager before
    # each test.
     
    def setUp(self):
        self.manager = ContactManager()

        self.alice = Contact(
            101, "Alice", "07111111111", "alice@example.com"
        )

    # Test that an empty manager contains
    # no contacts.

    def test_empty_manager(self):
        self.assertEqual(len(self.manager.contacts), 0)
        self.assertIsNone(self.manager.search_by_id(101))
