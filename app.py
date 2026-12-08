import tkinter as tk
from tkinter import messagebox


class CustomString:
    """Custom character-buffer string structure with manual search & replace."""

    def __init__(self, text: str = ""):
        self.chars = list(text)

    def set_text(self, text: str) -> None:
        self.chars = list(text)

    def length(self) -> int:
        count = 0
        for _ in self.chars:
            count += 1
        return count

    def get_text(self) -> str:
        result = ""
        for ch in self.chars:
            result += ch
        return result

    def find_all_indices(self, pattern: str) -> list[int]:
        n = self.length()
        m = len(pattern)
        if n == 0 or m == 0 or m > n:
            return []

        pattern_chars = list(pattern)
        indices = []
        i = 0
        while i <= n - m:
            j = 0
            while j < m and self.chars[i + j] == pattern_chars[j]:
                j += 1
            if j == m:
                indices.append(i)
            i += 1
        return indices

    def replace_first(self, old: str, new: str) -> tuple[bool, str]:
        if self.length() == 0:
            return False, "Error: Main text is empty. Please enter text first."
        if len(old) == 0:
            return False, "Error: Substring to find/replace cannot be empty."

        matches = self.find_all_indices(old)
        if not matches:
            return False, f"Substring '{old}' not found in text."

        idx = matches[0]
        old_len = len(old)
        updated = []

        for i in range(idx):
            updated.append(self.chars[i])
        for ch in list(new):
            updated.append(ch)
        for i in range(idx + old_len, self.length()):
            updated.append(self.chars[i])

        self.chars = updated
        return True, f"Replaced first occurrence of '{old}' at index {idx}."

    def replace_all(self, old: str, new: str) -> tuple[int, str]:
        if self.length() == 0:
            return 0, "Error: Main text is empty. Please enter text first."
        if len(old) == 0:
            return 0, "Error: Substring to find/replace cannot be empty."

        n = self.length()
        m = len(old)
        if m > n:
            return 0, f"Substring '{old}' not found in text."

        old_chars = list(old)
        new_chars = list(new)
        updated = []
        count = 0
        i = 0

        while i < n:
            matched = False
            if i <= n - m:
                j = 0
                while j < m and self.chars[i + j] == old_chars[j]:
                    j += 1
                if j == m:
                    matched = True

            if matched:
                for ch in new_chars:
                    updated.append(ch)
                i += m
                count += 1
            else:
                updated.append(self.chars[i])
                i += 1

        if count == 0:
            return 0, f"Substring '{old}' not found in text."

        self.chars = updated
        return count, f"Replaced {count} occurrence(s) of '{old}'."


class FindReplaceApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Find and Replace Utility — Micro Project #17")
        self.root.geometry("640x480")
        self.editor = CustomString()

        self._build_ui()

    def _build_ui(self) -> None:
        tk.Label(
            self.root,
            text="Find and Replace Utility (CustomString)",
            font=("Arial", 14, "bold"),
            pady=10,
        ).pack()

        tk.Label(self.root, text="Main Text:", anchor="w").pack(fill="x", padx=16)
        self.text_area = tk.Text(self.root, height=7, wrap="word", font=("Consolas", 11))
        self.text_area.pack(fill="x", padx=16, pady=(4, 8))

        btn_row_1 = tk.Frame(self.root)
        btn_row_1.pack(fill="x", padx=16, pady=4)

        tk.Button(btn_row_1, text="Set / Sync Text", command=self.set_text).pack(side="left", padx=(0, 6))
        tk.Button(btn_row_1, text="Show Info & Length", command=self.show_info).pack(side="left", padx=6)
        tk.Button(btn_row_1, text="Clear All", command=self.clear_all).pack(side="left", padx=6)

        inputs_frame = tk.Frame(self.root)
        inputs_frame.pack(fill="x", padx=16, pady=(10, 4))

        tk.Label(inputs_frame, text="Find Substring:").grid(row=0, column=0, sticky="w", pady=4)
        self.find_entry = tk.Entry(inputs_frame, width=32, font=("Consolas", 11))
        self.find_entry.grid(row=0, column=1, sticky="w", padx=8, pady=4)

        tk.Label(inputs_frame, text="Replace With:").grid(row=1, column=0, sticky="w", pady=4)
        self.replace_entry = tk.Entry(inputs_frame, width=32, font=("Consolas", 11))
        self.replace_entry.grid(row=1, column=1, sticky="w", padx=8, pady=4)

        btn_row_2 = tk.Frame(self.root)
        btn_row_2.pack(fill="x", padx=16, pady=6)

        tk.Button(btn_row_2, text="Find All Indices", command=self.find_substring).pack(side="left", padx=(0, 6))
        tk.Button(btn_row_2, text="Replace First", command=self.replace_first).pack(side="left", padx=6)
        tk.Button(btn_row_2, text="Replace All", command=self.replace_all).pack(side="left", padx=6)

        tk.Label(self.root, text="Result / Status:", anchor="w").pack(fill="x", padx=16, pady=(8, 0))
        self.status_box = tk.Text(
            self.root,
            height=6,
            wrap="word",
            state="disabled",
            bg="#f4f4f4",
            font=("Consolas", 10),
        )
        self.status_box.pack(fill="both", expand=True, padx=16, pady=(4, 14))

    def _log(self, message: str) -> None:
        self.status_box.config(state="normal")
        self.status_box.delete("1.0", tk.END)
        self.status_box.insert(tk.END, message)
        self.status_box.config(state="disabled")

    def _sync_from_editor_box(self) -> str:
        raw = self.text_area.get("1.0", "end-1c")
        self.editor.set_text(raw)
        return raw

    def _refresh_text_box(self) -> None:
        self.text_area.delete("1.0", tk.END)
        self.text_area.insert(tk.END, self.editor.get_text())

    def set_text(self) -> None:
        raw = self._sync_from_editor_box()
        if len(raw) == 0:
            self._log("Text buffer is empty. Enter text above and click 'Set / Sync Text'.")
        else:
            self._log(f"Text stored in CustomString (Length: {self.editor.length()} characters).")

    def show_info(self) -> None:
        raw = self._sync_from_editor_box()
        if self.editor.length() == 0:
            self._log("Current text is empty (Length: 0).")
        else:
            self._log(f"Length: {self.editor.length()} characters\nText: {raw}")

    def clear_all(self) -> None:
        self.editor.set_text("")
        self.text_area.delete("1.0", tk.END)
        self.find_entry.delete(0, tk.END)
        self.replace_entry.delete(0, tk.END)
        self._log("Cleared text buffer and input fields.")

    def find_substring(self) -> None:
        self._sync_from_editor_box()
        if self.editor.length() == 0:
            messagebox.showwarning("Empty Text", "Please enter some main text first.")
            self._log("Error: Main text is empty.")
            return

        pattern = self.find_entry.get()
        if len(pattern) == 0:
            messagebox.showwarning("Empty Pattern", "Please enter a substring to find.")
            self._log("Error: Search substring cannot be empty.")
            return

        indices = self.editor.find_all_indices(pattern)
        if indices:
            self._log(f"Found '{pattern}' at indices: {indices}\nTotal occurrences: {len(indices)}")
        else:
            self._log(f"Substring '{pattern}' not found.")

    def replace_first(self) -> None:
        self._sync_from_editor_box()
        old = self.find_entry.get()
        new = self.replace_entry.get()
        ok, msg = self.editor.replace_first(old, new)
        if ok:
            self._refresh_text_box()
        self._log(msg)

    def replace_all(self) -> None:
        self._sync_from_editor_box()
        old = self.find_entry.get()
        new = self.replace_entry.get()
        _, msg = self.editor.replace_all(old, new)
        self._refresh_text_box()
        self._log(msg)


if __name__ == "__main__":
    root = tk.Tk()
    app = FindReplaceApp(root)
    root.mainloop()