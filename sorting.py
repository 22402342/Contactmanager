# Sorting contacts alphabetically
# via merge sort algorithm. 

def merge_sort(contacts):
    if len(contacts) <= 1:
        return contacts
    middle = len(contacts) // 2
    left = contacts[:middle]
    right = contacts[middle:]
    left = merge_sort(left)
    right = merge_sort[right]
    return merge(left, right)

# Merge two sorted contacts list
# into 1.

def merge(left, right):
    result = []
    left_position = 0
    right_position = 0
    while left_position < len(left) and right_position < len(right):
        if left[left_position].name.lower() <= right[right_position].name.lower():
            result.append(left[left_position])
            left_position += 1
        else:
            result.append(right[right_position])
            right_position += 1
    result.extend(left[left_position:])
    result.extend(right[right_position:])
    return result




