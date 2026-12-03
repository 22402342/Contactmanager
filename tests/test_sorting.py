import unittest
from contact import Contact
from sorting import merge_sort


class TestMergeSort(unittest.TestCase):

    # Make a Contact object to use in
    # sorting tests.

    def make_contact(self, contact_id, name):
        return Contact(
            contact_id, name, "07000000000", "test@example.com"
        )

    # Test that sorting an empty list
    # returns an empty list.

    def test_empty_list(self):
        result = merge_sort([])

        self.assertEqual(result, [])

    # Test that a with one contact
    # remains unchanged.

    def test_single_contact(self):
        contacts = [self.make_contact(101, "Brenda")]

        result = merge_sort(contacts)

        self.assertEqual(result[0].name, "Brenda")
        self.assertEqual(len(result), 1)

    # Test that unsorted contacts are
    # sorted in an alphabetical
    # order.

    def test_unsorted_contacts(self):
        contacts = [
            self.make_contact(101, "Clive"),
            self.make_contact(102, "Andrew"),
            self.make_contact(103, "Brian")
        ]

        result = merge_sort(contacts)

        names = [contact.name for contact in result]

        self.assertEqual(names, ["Andrew", "Brian", "Clive"])

    # Test sorting contacts given in
    # reverse alphabetical order.

    def test_reverse_order(self):
        contacts = [
            self.make_contact(101, "Clive"),
            self.make_contact(102, "Brian"),
            self.make_contact(103, "Andrew")
        ]

        result = merge_sort(contacts)

        names = [contact.name for contact in result]

        self.assertEqual(names, ["Andrew", "Brian", "Clive"])

    # Test that contacts that have
    # duplicate names retain their
    # order.

    def test_duplicate_names(self):
        contacts = [
            self.make_contact(101, "Brian"),
            self.make_contact(102, "Andrew"),
            self.make_contact(103, "Brian")
        ]

        result = merge_sort(contacts)

        ids = [contact.contact_id for contact in result]

        self.assertEqual(ids, [102, 101, 103])


if __name__ == "__main__":
    unittest.main()
    