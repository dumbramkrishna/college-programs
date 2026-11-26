"""
Insertion Sort

Insertion sort builds a sorted section at the start of the list. It takes one
element at a time and inserts it into its correct position among the elements
that are already sorted, just like arranging playing cards in your hand.

Time complexity : O(n^2) average/worst case, O(n) when already sorted.
Space complexity: O(1) -- the list is sorted in place.
"""


def insertion_sort(numbers):
    """Sort a list of numbers in ascending order and return it."""
    # Start from the second element; the first element is a sorted list of one.
    for i in range(1, len(numbers)):
        key = numbers[i]   # the element we want to insert
        j = i - 1

        # Shift larger elements one position to the right to make room for key.
        while j >= 0 and numbers[j] > key:
            numbers[j + 1] = numbers[j]
            j -= 1

        # Place key in its correct position.
        numbers[j + 1] = key

    return numbers
