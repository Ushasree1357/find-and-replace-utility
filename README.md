# Find and Replace Utility

A menu-driven Python micro project implementing manual substring search, occurrence counting, and non-overlapping replacement using a custom `list[str]`-backed `CustomString` data structure.

## Data Structure

The core `CustomString` class (in `custom_string.py`) stores text internally as a mutable Python list of single-character strings (`list[str]`). All operations—`find_all`, `count_occurrences`, `replace_first`, and `replace_all`—are implemented manually via character-by-character index comparisons without using built-in `str.find()` or `str.replace()`.

## Project Structure

- `custom_string.py` — `CustomString` class with manual search and replace algorithms.
- `main.py` — Interactive menu-driven CLI (`while` loop with 6 options and input validation).
- `test_custom_string.py` — Runnable expected-versus-actual test suite covering 10 normal and edge-case scenarios.
- `REPORT.md` — Structured 4–6 page academic report draft.

## How to Run

### Run the interactive CLI
```bash
python3 main.py
```

### Run the test suite
```bash
python3 test_utility.py
```

## Sample Run

```text
Welcome to the Find and Replace Utility!

=============================================
       FIND AND REPLACE UTILITY
=============================================
1. Set / update text
2. Display text and length
3. Find substring (indices & count)
4. Replace first occurrence
5. Replace all occurrences (non-overlapping)
6. Exit
---------------------------------------------
Enter your choice (1-6): 1
Enter new text: data structures and data algorithms
Text updated successfully (length: 35).

Enter your choice (1-6): 3
Enter substring to find: data
Pattern "data" found 2 time(s) at indices: [0, 20]

Enter your choice (1-6): 4
Enter substring to replace: data
Enter replacement string: core
First occurrence replaced.
Updated text: "core structures and data algorithms"

Enter your choice (1-6): 5
Enter substring to replace: a
Enter replacement string: @
Replaced 4 occurrence(s).
Updated text: "core structures @nd d@t@ @lgorithms"

Enter your choice (1-6): 6
Exiting Find and Replace Utility. Goodbye!
```
