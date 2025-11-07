def merge_sort(orders):
    # Base case: a list of zero or one element is already sorted
    if len(orders) <= 1:
        return orders

    # Divide step
    mid = len(orders) // 2
    left_half = orders[:mid]
    right_half = orders[mid:]

    # Recursive sort on each half
    left_sorted = merge_sort(left_half)
    right_sorted = merge_sort(right_half)

    # Conquer step: merge sorted halves
    return merge(left_sorted, right_sorted)


def merge(left, right):
    sorted_list = []
    i = j = 0

    # Compare elements and merge them in ascending order
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            sorted_list.append(left[i])
            i += 1
        else:
            sorted_list.append(right[j])
            j += 1

    
    return sorted_list


# Example Input: List of orders with (Order ID, Delivery Time)
orders = [
     45,
     15,
     30,
     10,
     25
]

print("Original Orders:")
for i in orders:
    print(i)

# Sorting the orders by delivery time
sorted_orders = merge_sort(orders)

print("\nSorted Orders by Delivery Time (Ascending):")
for j in sorted_orders:
    print(j)
