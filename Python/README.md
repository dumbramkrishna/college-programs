# Python

Python programs for Class 12 Computer Science (Karnataka Board).

Each program focuses on **one concept** and lives in its own folder. Every
folder has a README that explains the idea behind the program.

## Folders

| Folder | Topic |
| ------ | ----- |
| [`sorting/`](sorting/README.md) | Bubble sort, insertion sort, and selection sort |

## How to use a program

The `.py` files contain only the algorithm, written as a function. Open a Python
shell inside the folder and import the function you need:

```bash
cd sorting
python3
```

```python
>>> from bubble_sort import bubble_sort
>>> bubble_sort([5, 2, 9, 1, 7])
[1, 2, 5, 7, 9]
```
