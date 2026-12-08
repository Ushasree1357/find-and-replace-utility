"""Menu-driven CLI for the Find and Replace Utility (Title #17)."""

from custom_string import CustomString


def print_menu() -> None:
    """Display the main menu options."""
    print("\n" + "=" * 45)
    print("       FIND AND REPLACE UTILITY")
    print("=" * 45)
    print("1. Set / update text")
    print("2. Display text and length")
    print("3. Find substring (indices & count)")
    print("4. Replace first occurrence")
    print("5. Replace all occurrences (non-overlapping)")
    print("6. Exit")
    print("-" * 45)


def handle_set_text(cs: CustomString) -> None:
    """Prompt user to set or update the main text."""
    text = input("Enter new text: ")
    cs.set_text(text)
    print(f"Text updated successfully (length: {cs.length()}).")


def handle_display_text(cs: CustomString) -> None:
    """Display the current text and its character length."""
    if cs.is_empty():
        print("Current text is empty (length: 0).")
    else:
        print(f"Current text : \"{cs.get_text()}\"")
        print(f"Length       : {cs.length()}")


def handle_find_substring(cs: CustomString) -> None:
    """Find all starting indices and occurrence count of a substring."""
    if cs.is_empty():
        print("Error: Main text is empty. Please set text first.")
        return

    pattern = input("Enter substring to find: ")
    if pattern == "":
        print("Error: Search pattern cannot be empty.")
        return

    indices = cs.find_all(pattern)
    count = len(indices)
    if count == 0:
        print(f"Pattern \"{pattern}\" not found in the text.")
    else:
        print(f"Pattern \"{pattern}\" found {count} time(s) at indices: {indices}")


def handle_replace_first(cs: CustomString) -> None:
    """Replace the first occurrence of a substring."""
    if cs.is_empty():
        print("Error: Main text is empty. Please set text first.")
        return

    old = input("Enter substring to replace: ")
    if old == "":
        print("Error: Search pattern cannot be empty.")
        return

    new = input("Enter replacement string: ")
    if cs.replace_first(old, new):
        print("First occurrence replaced.")
        print(f"Updated text: \"{cs.get_text()}\"")
    else:
        print(f"Pattern \"{old}\" not found. No changes made.")


def handle_replace_all(cs: CustomString) -> None:
    """Replace all non-overlapping occurrences of a substring."""
    if cs.is_empty():
        print("Error: Main text is empty. Please set text first.")
        return

    old = input("Enter substring to replace: ")
    if old == "":
        print("Error: Search pattern cannot be empty.")
        return

    new = input("Enter replacement string: ")
    count = cs.replace_all(old, new)
    if count > 0:
        print(f"Replaced {count} occurrence(s).")
        print(f"Updated text: \"{cs.get_text()}\"")
    else:
        print(f"Pattern \"{old}\" not found. No changes made.")


def main() -> None:
    """Run the interactive menu loop."""
    cs = CustomString()
    print("Welcome to the Find and Replace Utility!")

    while True:
        print_menu()
        try:
            choice = input("Enter your choice (1-6): ").strip()
            if choice == "1":
                handle_set_text(cs)
            elif choice == "2":
                handle_display_text(cs)
            elif choice == "3":
                handle_find_substring(cs)
            elif choice == "4":
                handle_replace_first(cs)
            elif choice == "5":
                handle_replace_all(cs)
            elif choice == "6":
                print("Exiting Find and Replace Utility. Goodbye!")
                break
            else:
                print("Invalid choice. Please enter a number between 1 and 6.")
        except (EOFError, KeyboardInterrupt):
            print("\nExiting Find and Replace Utility. Goodbye!")
            break


if __name__ == "__main__":
    main()
