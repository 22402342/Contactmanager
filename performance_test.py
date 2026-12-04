from time import perf_counter
from contact import Contact
from contact_manager import ContactManager
from sorting import merge_sort


def run_performance_test(size):
    manager = ContactManager()

    # Generate fictional contacts in reverse
    # alphabetical order.
    
    for contact_id in range(size):
        contact = Contact(
            contact_id,
            f"Person {size - contact_id:07d}",
            "07000000000",
            "test@example.com"
        )

        manager.add_contact(contact)

    # 1st test: Measure average 
    # dictionary lookup time.
    
    start = perf_counter()

    for i in range(10000):
        manager.search_by_id(i % size)

    id_time = (perf_counter() - start) * 1000 / 10000

    # 2nd test: Measure linear search for a
    # missing name.

    start = perf_counter()

    for _ in range(3):
        assert manager.search_by_name("Missing Person") is None

    name_time = (perf_counter() - start) * 1000 / 3

    # 3rd test: Measure merge sort.

    contacts_list = list(manager.contacts.values())

    start = perf_counter()

    sorted_contacts = merge_sort(contacts_list)

    sort_time = (perf_counter() - start) * 1000

    # Chek that sorting produced the
    # correct result.
    assert len(sorted_contacts) == size
    assert sorted_contacts[0].name == "Person 0000001"

    # Disp;ay results in milleseconds.
    print(
        f"{size:>8} | "
        f"{id_time:>12.6f} | "
        f"{name_time:>12.3f} | "
        f"{sort_time:>12.3f}"
    )


print("Contacts | ID lookup ms | Name search ms | Merge Sort ms")
print("-" * 58)
for size in (1000, 10000, 100000):
    run_performance_test(size)


# Stress test using a million contacts

RUN_THE_MILLION_TEST = False

if RUN_THE_MILLION_TEST:
    manager = ContactManager()

    for contact_id in range(1_000_000):
        manager.add_contact(
            Contact(
                contact_id,
                f"Person {contact_id}",
                "07000000000",
                "test@example.com"
            )
        )

    assert len(manager.contacts) == 1_000_000

    found = manager.search_by_id(999_999)

    assert found is not None
    assert found.contact_id == 999_999

    print("The one million contact stress test: PASS")
    
