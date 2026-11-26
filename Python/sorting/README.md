# Sorting Algorithms

**Sorting** means arranging the elements of a list in a particular order —
usually **ascending** (smallest to largest) or **descending** (largest to
smallest).

```
Before sorting: [5, 2, 9, 1, 7]
After sorting:  [1, 2, 5, 7, 9]
```

Sorting makes data easier to search, compare, and display. In Class 12 Computer
Science we study three simple comparison-based sorting algorithms.

## Files in this folder

| File | Algorithm |
| ---- | --------- |
| `bubble_sort.py` | Bubble sort |
| `insertion_sort.py` | Insertion sort |
| `selection_sort.py` | Selection sort |

Every file contains **only** the sorting function, with comments explaining each
step.

## Comparison

| Algorithm | Idea | Average time | Extra space |
| --------- | ---- | ------------ | ----------- |
| Bubble sort | Repeatedly swap adjacent elements that are out of order | O(n²) | O(1) |
| Insertion sort | Insert each element into its correct place in the sorted part | O(n²) | O(1) |
| Selection sort | Repeatedly pick the smallest element and move it to the front | O(n²) | O(1) |

All three sort the list **in place** (they rearrange the original list) and use
only a few extra variables, so the extra space is O(1).

## 1. Bubble Sort

**Idea:** Compare each pair of adjacent elements. If they are in the wrong order,
swap them. After one full pass, the largest element has "bubbled" to the end.
Repeat for the remaining elements.

**Example:** `[5, 2, 9, 1]`

- Pass 1: `5 > 2` swap → `[2, 5, 9, 1]`; `5 < 9` keep; `9 > 1` swap → `[2, 5, 1, 9]` (9 is now fixed at the end)
- Pass 2: `2 < 5` keep; `5 > 1` swap → `[2, 1, 5, 9]` (5 is fixed)
- Pass 3: `2 > 1` swap → `[1, 2, 5, 9]` (sorted)

If a pass makes no swaps, the list is already sorted, so the function stops
early. That is why bubble sort is fast on an already-sorted list.

## 2. Insertion Sort

**Idea:** Imagine sorting playing cards in your hand. Take one element at a time
and insert it into its correct position among the already-sorted elements on its
left.

**Example:** `[5, 2, 9, 1]`

- Take `2`: insert before `5` → `[2, 5, 9, 1]`
- Take `9`: already in place → `[2, 5, 9, 1]`
- Take `1`: insert at the front → `[1, 2, 5, 9]`

Insertion sort is fast for lists that are already nearly sorted.

## 3. Selection Sort

**Idea:** Find the smallest element in the unsorted part of the list and swap it
into the first unsorted position. Repeat until the whole list is sorted.

**Example:** `[5, 2, 9, 1]`

- Smallest is `1` → swap with `5` → `[1, 2, 9, 5]`
- Smallest of the rest is `2` → already in place → `[1, 2, 9, 5]`
- Smallest of the rest is `5` → swap with `9` → `[1, 2, 5, 9]`

## Using the functions

All three functions take a list and return the sorted list.

```python
>>> from bubble_sort import bubble_sort
>>> bubble_sort([5, 2, 9, 1, 7])
[1, 2, 5, 7, 9]
```

Swap the import for `insertion_sort` or `selection_sort` to try the others. Import
them from inside this folder (or open a Python shell here).

To sort in **descending** order, reverse the comparison in each function (`>`
becomes `<` and `<` becomes `>`).

## Which one should you use?

For small lists (like the ones in exams) all three are fine. In real programs,
Python's built-in `sorted()` and `list.sort()` are much faster because they use an
efficient algorithm (Timsort). These programs are here to understand **how**
sorting works, not to replace the built-in functions.
