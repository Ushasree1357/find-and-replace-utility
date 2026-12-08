# Find and Replace Utility (Title #17)

**Course:** Data Structures  
**Program:** VIII B.Tech CSE (AIML)  
**Submission Date:** December 11, 2026  
**Student Name:** `[Your Name Here]`  
**Roll Number:** `[Your Roll Number Here]`  

---

## 1. Title & Assignment Metadata

- **Project Title:** Find and Replace Utility (Title #17: Substring Search and Replace)
- **Category:** Strings
- **Difficulty:** Medium
- **Language:** Python 3
- **Core Constraint:** Manual character-list (`list[str]`) implementation without built-in `str.find()` or `str.replace()`.

---

## 2. Problem Statement and Objectives

### Problem Statement
In text editors, compilers, and data-processing pipelines, searching for a substring and replacing occurrences are fundamental string operations. High-level languages provide built-in helpers (`str.find()`, `str.replace()`), which abstract away the underlying character-array traversal and memory reconstruction. The goal of this micro project is to design and implement a menu-driven **Find and Replace Utility** from scratch using a custom character-list data structure.

### Objectives
1. Implement a `CustomString` class backed by a mutable `list[str]` of characters.
2. Perform substring search, occurrence counting, first-occurrence replacement, and non-overlapping global replacement using explicit index-based character comparisons.
3. Provide a robust, menu-driven CLI with input validation and graceful handling of edge cases (empty text, empty pattern, pattern not found, pattern longer than text).
4. Verify correctness through an automated test suite covering normal and boundary scenarios.

---

## 3. Custom Data Structure & Algorithm Design

### Data Structure: `CustomString`
Python strings (`str`) are immutable. To model a mutable character buffer, `CustomString` stores characters in `self._chars: list[str]`. Each element is a single-character string, enabling $O(1)$ indexed character access (`self._chars[i]`).

### Algorithms

1. **Substring Search (`find_all(pattern)`):**
   - Uses a sliding-window naive pattern-matching approach.
   - For each starting index `i` from `0` to `n - m` (where `n = len(text)` and `m = len(pattern)`), compare `self._chars[i + j]` with `pattern[j]` for `j` in `0..m-1`.
   - If all `m` characters match, append `i` to `indices`.

2. **Replace First (`replace_first(old, new)`):**
   - Locates the first matching index `idx` using `_find_first_index(old)`.
   - Constructs a new character list `new_chars` by copying `self._chars[0:idx]`, appending characters of `new`, and copying `self._chars[idx + len(old):n]`.

3. **Replace All (`replace_all(old, new)`):**
   - Scans `self._chars` left-to-right with index `i`.
   - Whenever `old` matches at `i`, appends characters of `new` to `new_chars`, increments `replacements`, and advances `i` by `m` (ensuring non-overlapping replacements).
   - Otherwise, copies `self._chars[i]` and advances `i` by `1`.

### Time and Space Complexity

| Operation | Time Complexity | Space Complexity | Notes |
| :--- | :--- | :--- | :--- |
| `set_text(text)` | $O(n)$ | $O(n)$ | Copies $n$ characters into `list[str]` |
| `length()` | $O(1)$ | $O(1)$ | Returns `len(self._chars)` |
| `find_all(pattern)` | $O((n - m + 1) \cdot m)$ | $O(k)$ | $k$ = number of matches |
| `replace_first(old, new)` | $O(n \cdot m + r)$ | $O(n + r)$ | $r$ = `len(new)` |
| `replace_all(old, new)` | $O(n \cdot m + k \cdot r)$ | $O(n + k \cdot r)$ | Non-overlapping scan |

---

## 4. Menu Workflow and Implementation Overview

The CLI in `main.py` runs an infinite `while True` loop presenting six options:
1. **Set / update text** — Reads a line of text and updates `CustomString`.
2. **Display text and length** — Prints the current string and its character count.
3. **Find substring** — Validates non-empty text and pattern, then prints all starting indices and total count.
4. **Replace first occurrence** — Replaces the first match if found and displays the updated text.
5. **Replace all occurrences** — Performs non-overlapping replacement of all matches and reports the count.
6. **Exit** — Terminates the loop cleanly.

Invalid menu choices, `EOFError`, and `KeyboardInterrupt` are caught and handled without crashing.

---

## 5. Test Cases and Edge-Case Results

All 8 test cases in `test_custom_string.py` passed (`8/8`):

| Test ID | Scenario | Expected Output | Actual Output | Status |
| :--- | :--- | :--- | :--- | :--- |
| TC1 | Find multiple occurrences (`'data'`) | `([0, 20], 2)` | `([0, 20], 2)` | PASS |
| TC2 | Replace first (`'hello'` -> `'hi'`) | `(True, 'hi world, hello python')` | `(True, 'hi world, hello python')` | PASS |
| TC3 | Non-overlapping `replace_all` (`'aa'` -> `'b'` in `'aaaa'`) | `(2, 'bb')` | `(2, 'bb')` | PASS |
| TC4 | Empty main text | `([], 0, False, 0)` | `([], 0, False, 0)` | PASS |
| TC5 | Empty search pattern | `([], 0, False, 0, 'sample text')` | `([], 0, False, 0, 'sample text')` | PASS |
| TC6 | Pattern not found (`'graph'`) | `([], 0, False, 0, 'binary search tree')` | `([], 0, False, 0, 'binary search tree')` | PASS |
| TC7 | Pattern longer than text | `([], False, 0)` | `([], False, 0)` | PASS |
| TC8 | Replace all with empty string (deletion) | `(2, '-bar-')` | `(2, '-bar-')` | PASS |

---

## 6. Limitations, Future Enhancements, and Conclusion

### Limitations
- The naive sliding-window search has worst-case $O(n \cdot m)$ time complexity (e.g., searching `"aaab"` in `"aaaa...a"`).
- Search is case-sensitive by default.

### Future Enhancements
- Implement the **Knuth-Morris-Pratt (KMP)** or **Boyer-Moore** algorithm for $O(n + m)$ worst-case substring search.
- Add an optional case-insensitive search/replace toggle and undo history stack.

### Conclusion
The Find and Replace Utility successfully demonstrates how string search and replacement can be built from first principles using a character-list data structure, complete with edge-case validation and automated testing.
