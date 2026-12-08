"""CustomString data structure backed by a character list (list[str]).

Provides manual substring search, occurrence counting, and replacement
operations using character-by-character index comparisons without relying
on built-in str.find() or str.replace().
"""

from typing import List


class CustomString:
    """A mutable string-like data structure backed by a list of characters."""

    def __init__(self, text: str = "") -> None:
        """Initialize CustomString from a Python string."""
        self._chars: List[str] = [ch for ch in text]

    def set_text(self, text: str) -> None:
        """Replace the stored character list with characters from `text`."""
        self._chars = [ch for ch in text]

    def get_text(self) -> str:
        """Return the current text as a Python string."""
        return "".join(self._chars)

    def length(self) -> int:
        """Return the number of characters in the stored text."""
        return len(self._chars)

    def is_empty(self) -> bool:
        """Return True if the stored text has zero characters."""
        return len(self._chars) == 0

    def find_all(self, pattern: str) -> List[int]:
        """Return all starting indices where `pattern` occurs in the text.

        Uses a manual naive character-by-character sliding window comparison.
        Returns an empty list if `pattern` is empty or longer than the text.
        """
        n = len(self._chars)
        m = len(pattern)
        if m == 0 or m > n:
            return []

        indices: List[int] = []
        for i in range(n - m + 1):
            matched = True
            for j in range(m):
                if self._chars[i + j] != pattern[j]:
                    matched = False
                    break
            if matched:
                indices.append(i)
        return indices

    def count_occurrences(self, pattern: str) -> int:
        """Return the number of times `pattern` appears in the text.

        Counts overlapping matches by checking each possible start index.
        """
        n = len(self._chars)
        m = len(pattern)
        if m == 0 or m > n:
            return 0

        count = 0
        for i in range(n - m + 1):
            matched = True
            for j in range(m):
                if self._chars[i + j] != pattern[j]:
                    matched = False
                    break
            if matched:
                count += 1
        return count

    def _find_first_index(self, pattern: str) -> int:
        """Return the starting index of the first occurrence, or -1 if not found."""
        n = len(self._chars)
        m = len(pattern)
        if m == 0 or m > n:
            return -1

        for i in range(n - m + 1):
            matched = True
            for j in range(m):
                if self._chars[i + j] != pattern[j]:
                    matched = False
                    break
            if matched:
                return i
        return -1

    def replace_first(self, old: str, new: str) -> bool:
        """Replace the first occurrence of `old` with `new`.

        Returns True if a replacement was made, False if `old` is empty or
        not found in the text.
        """
        if len(old) == 0:
            return False

        idx = self._find_first_index(old)
        if idx == -1:
            return False

        new_chars: List[str] = []
        for i in range(idx):
            new_chars.append(self._chars[i])
        for ch in new:
            new_chars.append(ch)
        for i in range(idx + len(old), len(self._chars)):
            new_chars.append(self._chars[i])

        self._chars = new_chars
        return True

    def replace_all(self, old: str, new: str) -> int:
        """Replace all non-overlapping occurrences of `old` with `new`.

        Returns the total number of replacements performed. If `old` is empty
        or not found, returns 0 and leaves the text unchanged.
        """
        n = len(self._chars)
        m = len(old)
        if m == 0 or m > n:
            return 0

        new_chars: List[str] = []
        replacements = 0
        i = 0

        while i < n:
            if i <= n - m:
                matched = True
                for j in range(m):
                    if self._chars[i + j] != old[j]:
                        matched = False
                        break
                if matched:
                    for ch in new:
                        new_chars.append(ch)
                    replacements += 1
                    i += m
                    continue

            new_chars.append(self._chars[i])
            i += 1

        if replacements > 0:
            self._chars = new_chars
        return replacements

    def __len__(self) -> int:
        return self.length()

    def __str__(self) -> str:
        return self.get_text()
