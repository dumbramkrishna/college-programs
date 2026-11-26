# College Programs — Class 12 Computer Science

Programs for **Class 12 (Grade 12), Karnataka Board — Computer Science**.

This repository collects the algorithms and programs from the syllabus in one
place. It is kept small and readable so it is easy to revise before practical
exams. Each folder has its own README explaining the topic, and the code is
commented to show the logic step by step.

## Contents

| Folder | Topic |
| ------ | ----- |
| [`Python/`](Python/README.md) | Python programs and algorithms |
| [`SQL/`](SQL/README.md) | SQL queries and database programs |

## How to use

Every `.py` file contains a single function (one algorithm per file). Import the
function and call it with a list:

```python
from bubble_sort import bubble_sort

print(bubble_sort([5, 2, 9, 1, 7]))   # [1, 2, 5, 7, 9]
```

Run the import from the folder that contains the file (for example,
`Python/sorting/`), or open the Python shell inside that folder.

## Conventions

- One program per file, named after the algorithm.
- Each function has a docstring and inline comments explaining the logic.
- Only the standard Python library is used — no extra packages to install.

## Contributing

This project is maintained for students of Milagres PU College, Kallianpur,
Udupi. New contributions are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md)
for how to add a program, the code style, and the pull request checklist.
