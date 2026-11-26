# Contributing to College Programs

Thanks for wanting to help! This repository is a shared collection of **Class 12
(Grade 12) Computer Science** programs for students of **Milagres PU College,
Kallianpur, Udupi (Karnataka Board)**. It grows through contributions from
students like you.

You do not need to be a Git expert to contribute — there is a browser-only
option further down.

## Who can contribute

- Students of Milagres PU College (any section or batch).
- Anyone learning Class 12 Computer Science who finds something useful to add.

## Ways you can help

- **Add a program** — a new algorithm or topic from the syllabus.
- **Fix a bug** — a wrong result, a crash, or an edge case.
- **Improve explanations** — clearer comments, better README notes, worked examples.
- **Report problems** — open an issue if something does not work.

## What belongs here

- Programs from the Class 12 Karnataka Board Computer Science syllabus.
- One concept per file, kept small and readable.
- Your own work (see [Academic integrity](#academic-integrity)).

## Project layout

```
college-programs/
├── Python/            # Python programs, grouped by topic folder
│   └── sorting/       # one folder per topic, each with a README
└── SQL/               # SQL programs (coming soon)
```

Add a **new folder** for a new topic (for example `Python/searching/`) and give
it a `README.md` that explains the topic and links the files.

## Adding a Python program

1. Put the file in the correct topic folder. If the topic has no folder yet,
   create one with a lowercase name, e.g. `searching`, `stack`.
2. Use one program per file, named in `snake_case` (`binary_search.py`).
3. Keep the file focused: write the algorithm as a **function**, with a
   docstring and comments explaining the steps. Avoid demo/menu code unless the
   topic needs it.
4. Use only the Python **standard library** — no `pip install` steps.
5. Update the folder's `README.md` (what the program does, how to run it, and a
   small example).

Starter template:

```python
"""
Algorithm name

One or two lines explaining the idea.

Time complexity : O(...)
Space complexity: O(...)
"""


def my_algorithm(data):
    """Do the work and return the result."""
    # explain each step with a short comment
    ...
    return data
```

## Adding SQL

- Give each topic its own folder (e.g. `SQL/basics/`) with a `README.md`.
- Include the `CREATE TABLE` statements, sample rows, the queries, and the
  expected output.
- Prefer a `.sql` file per topic plus the explanation in the README.

## Code style

- Python: 4-space indentation, `snake_case` names, a docstring, and short
  comments that explain **why**, not just what.
- Keep lines reasonably short (about 79–100 characters).
- Sort in ascending order unless the topic says otherwise; mention how to switch
  to descending.
- Remove debug prints before committing.

## Testing your program

Run it before you submit:

```bash
cd Python/sorting
python3
```

```python
>>> from bubble_sort import bubble_sort
>>> bubble_sort([5, 2, 9, 1, 7])
[1, 2, 5, 7, 9]
```

Try edge cases: an empty list, a single element, duplicates, and an
already-sorted list.

## How to contribute

### Option 1 — GitHub website (no Git needed)

1. Open the repository on GitHub and click **Fork** (top-right).
2. In your fork, open the correct folder and use **Add file → Create new file**
   (or edit an existing file).
3. Give the file a clear name and add your code.
4. Scroll down, write a short commit message, and click **Commit changes**.
5. Go to the **Pull requests** tab, click **New pull request**, and submit.

### Option 2 — Using Git

```bash
# 1. Fork the repo on GitHub, then clone YOUR fork
git clone https://github.com/<your-username>/college-programs.git
cd college-programs

# 2. Create a branch for your work
git checkout -b add-selection-sort

# 3. Make your changes, then test them

# 4. Stage and commit
git add .
git commit -m "Add selection sort with comments"

# 5. Push to your fork
git push origin add-selection-sort
```

Then open a pull request from your branch on GitHub.

## Commit messages

Keep them short and in the present tense:

- `Add insertion sort`
- `Fix off-by-one bug in bubble sort`
- `Improve sorting README examples`

## Pull request checklist

- [ ] The file is in the correct topic folder.
- [ ] It is one program per file, with a docstring and comments.
- [ ] I tested it, including edge cases.
- [ ] I updated the folder's `README.md`.
- [ ] I did not commit `__pycache__`, `.venv`, or editor files.
- [ ] The code is my own work and I understand it.

## Reporting issues

Open an issue and include:

- the file name,
- what you expected to happen,
- what actually happened (error message or wrong output).

## Academic integrity

This repository is for **learning**. Please:

- write programs you understand and can explain in your practical exam,
- write comments in your own words,
- do not copy someone else's code and present it as yours.

Helping a classmate understand is welcome; doing their exam work for them is not.

## Code of conduct

Be kind and respectful. This is a place for students to learn together — help
juniors, give friendly feedback, and keep discussions focused on the code.

## Questions?

Open an issue in the repository and a maintainer will help.

---

Maintained by students of **Milagres PU College, Kallianpur, Udupi**.
