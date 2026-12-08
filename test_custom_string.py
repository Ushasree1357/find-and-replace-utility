"""Test suite for CustomString covering normal and edge-case scenarios."""

import io
from contextlib import redirect_stdout
from unittest.mock import patch

from custom_string import CustomString
from main import main as run_cli


def run_test(name: str, expected, actual) -> bool:
    """Print expected vs actual output and return True if they match."""
    passed = expected == actual
    status = "PASS" if passed else "FAIL"
    print(f"[{status}] {name}")
    print(f"       Expected: {expected!r}")
    print(f"       Actual  : {actual!r}")
    return passed


def main() -> None:
    results = []

    # 1. Normal substring search (multiple occurrences)
    cs1 = CustomString("data structures and data algorithms")
    results.append(
        run_test(
            "TC1: Find multiple occurrences of 'data'",
            ([0, 20], 2),
            (cs1.find_all("data"), cs1.count_occurrences("data")),
        )
    )

    # 2. Replace first occurrence
    cs2 = CustomString("hello world, hello python")
    replaced = cs2.replace_first("hello", "hi")
    results.append(
        run_test(
            "TC2: Replace first occurrence of 'hello' -> 'hi'",
            (True, "hi world, hello python"),
            (replaced, cs2.get_text()),
        )
    )

    # 3. Replace all occurrences (non-overlapping)
    cs3 = CustomString("aaaa")
    count = cs3.replace_all("aa", "b")
    results.append(
        run_test(
            "TC3: Non-overlapping replace_all 'aa' -> 'b' in 'aaaa'",
            (2, "bb"),
            (count, cs3.get_text()),
        )
    )

    # 4. Edge case: Empty main text
    cs4 = CustomString("")
    results.append(
        run_test(
            "TC4: Empty main text find and replace",
            ([], 0, False, 0),
            (
                cs4.find_all("abc"),
                cs4.count_occurrences("abc"),
                cs4.replace_first("abc", "xyz"),
                cs4.replace_all("abc", "xyz"),
            ),
        )
    )

    # 5. Edge case: Empty search pattern
    cs5 = CustomString("sample text")
    results.append(
        run_test(
            "TC5: Empty search pattern",
            ([], 0, False, 0, "sample text"),
            (
                cs5.find_all(""),
                cs5.count_occurrences(""),
                cs5.replace_first("", "x"),
                cs5.replace_all("", "x"),
                cs5.get_text(),
            ),
        )
    )

    # 6. Edge case: Pattern not found
    cs6 = CustomString("binary search tree")
    results.append(
        run_test(
            "TC6: Pattern not found ('graph')",
            ([], 0, False, 0, "binary search tree"),
            (
                cs6.find_all("graph"),
                cs6.count_occurrences("graph"),
                cs6.replace_first("graph", "list"),
                cs6.replace_all("graph", "list"),
                cs6.get_text(),
            ),
        )
    )

    # 7. Boundary case: Pattern longer than text
    cs7 = CustomString("hi")
    results.append(
        run_test(
            "TC7: Pattern longer than main text",
            ([], False, 0),
            (
                cs7.find_all("hello"),
                cs7.replace_first("hello", "x"),
                cs7.replace_all("hello", "x"),
            ),
        )
    )

    # 8. Boundary case: Replace with empty string (deletion)
    cs8 = CustomString("foo-bar-foo")
    del_count = cs8.replace_all("foo", "")
    results.append(
        run_test(
            "TC8: Replace all with empty string (deletion)",
            (2, "-bar-"),
            (del_count, cs8.get_text()),
        )
    )

    # 9. Menu rejects an invalid choice and remains available
    output = io.StringIO()
    with patch("builtins.input", side_effect=["9", "6"]):
        with redirect_stdout(output):
            run_cli()
    results.append(
        run_test(
            "TC9: Invalid menu choice followed by Exit",
            (True, True),
            (
                "Invalid choice" in output.getvalue(),
                "Goodbye" in output.getvalue(),
            ),
        )
    )

    # 10. End-of-input during an operation exits cleanly
    output = io.StringIO()
    with patch("builtins.input", side_effect=["1", EOFError]):
        with redirect_stdout(output):
            run_cli()
    results.append(
        run_test(
            "TC10: End-of-input while setting text",
            True,
            "Goodbye" in output.getvalue(),
        )
    )

    total = len(results)
    passed = sum(1 for r in results if r)
    print(f"\nSummary: {passed}/{total} test cases passed.")
    if passed != total:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
