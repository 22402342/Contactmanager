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

    # Test that a contact can be added
    # and found by ID.

    def test_add_contact(self):
        self.assertTrue(self.manager.add_contact(self.alice))
        self.assertEqual(
            self.manager.search_by_id(101).name,
            "Alice"
        )

    # Ttest hat an exisitng ID cannot be
    # used twice.

    def test_duplicate_id(self):
        self.manager.add_contact(self.alice)

        lucas = Contact(
            101, "lucas", "07222222222", "lucas@example.com"
        )

        self.assertFalse(self.manager.add_contact(lucas))
        self.assertEqual(len(self.manager.contacts), 1)

    # Test that bname searching ignores
    # capitalisation.

    def test_search_by_name(self):
        self.manager.add_contact(self.alice)

        result = self.manager.search_by_name("ALICE")

        self.assertEqual(result.contact_id, 101)
    
