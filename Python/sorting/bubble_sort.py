"""
Bubble Sort

Bubble sort repeatedly compares adjacent elements and swaps them if they are
in the wrong order. After each pass, the largest remaining element "bubbles"
to the end of the list.

Time complexity : O(n^2) average/worst case, O(n) when already sorted.
Space complexity: O(1) -- the list is sorted in place.
"""


def bubble_sort(numbers):
    """Sort a list of numbers in ascending order and return it."""
    n = len(numbers)

    # We need at most n - 1 passes to sort the list.
    for i in range(n - 1):
        swapped = False

        # After i passes the last i elements are already in place,
        # so we only need to compare up to n - 1 - i.
        for j in range(n - 1 - i):
            if numbers[j] > numbers[j + 1]:
                # Swap the two adjacent elements.
                numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
                swapped = True

        # If no swaps happened, the list is already sorted.
        if not swapped:
            break

    return numbers
