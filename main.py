def bubble_sort(items):
    """Sort a list of items in ascending order in place and return it."""
    # This function has been refactored.
    end = len(items) - 1

    while end > 0:
        last_swap = 0

        for i in range(end):
            if items[i] > items[i + 1]:
                items[i], items[i + 1] = items[i + 1], items[i]
                last_swap = i + 1

        if last_swap == 0:
            break  # The list is already sorted

        # Only the unsorted prefix needs another pass
        end = last_swap

    return items

def sum_of_squares(numbers):
    """Return the sum of the squares of the supplied numbers."""
    # This function has been simplified.
    return sum(n * n for n in numbers)