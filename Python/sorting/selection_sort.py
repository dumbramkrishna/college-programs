"""
Selection Sort

Selection sort repeatedly finds the smallest element in the unsorted part of
the list and swaps it into the first unsorted position.

Time complexity : O(n^2) in all cases -- it always scans the remaining elements
                  to find the minimum.
Space complexity: O(1) -- the list is sorted in place.
"""


def selection_sort(numbers):
    """Sort a list of numbers in ascending order and return it."""
    n = len(numbers)

    for i in range(n - 1):
        # Assume the first unsorted element is the smallest.
        min_index = i

        # Look for a smaller element in the rest of the list.
        for j in range(i + 1, n):
            if numbers[j] < numbers[min_index]:
                min_index = j

        # Swap the smallest element into position i.
        if min_index != i:
            numbers[i], numbers[min_index] = numbers[min_index], numbers[i]

    return numbers
