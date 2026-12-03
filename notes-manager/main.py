from pathlib import Path
import re

NOTES_DIR = Path(__file__).resolve().parent / "notes"
RESERVED_NAMES = {
    "CON",
    "PRN",
    "AUX",
    "NUL",
    *(f"COM{i}" for i in range(1, 10)),
    *(f"LPT{i}" for i in range(1, 10)),
}


def initialize_notes():
    try:
        NOTES_DIR.mkdir(parents=True, exist_ok=True)
        return True

    except OSError as error:
        print(f"\nUnable to initialize notes directory: {error}")
        return False


def get_note_path(title):
    title = title.strip()

    if not title:
        raise ValueError("Note title cannot be empty.")

    if len(title) > 80:
        raise ValueError("Note title cannot exceed 80 characters.")

    if title.upper() in RESERVED_NAMES:
        raise ValueError("This title is reserved by the operating system.")

    if title.endswith("."):
        raise ValueError("Note title cannot end with a dot.")

    if any(char in '<>:"/\\|?*' or ord(char) < 32 for char in title):
        raise ValueError("Note title contains invalid characters.")

    filename = re.sub(r"\s+", "-", title)
    return NOTES_DIR / f"{filename}.txt"


def get_notes():
    try:
        return sorted(NOTES_DIR.glob("*.txt"), key=lambda note: note.name.lower())

    except OSError as error:
        print(f"\nUnable to retrieve notes: {error}")
        return []


def display_notes():
    notes = get_notes()

    if not notes:
        print("\nNo notes found.")
        return []

    print("\nYour Notes:")

    for index, note in enumerate(notes, start=1):
        print(f"{index}. {note.stem}")

    return notes


def get_note_content():
    print("\nEnter your note content.")
    print("Type END on a separate line to finish.\n")

    lines = []

    while True:
        line = input()

        if line == "END":
            break

        lines.append(line)

    return "\n".join(lines)


def create_note():
    print("\n--- Create a New Note ---")

    title = input("Enter note title: ").strip()

    try:
        note_path = get_note_path(title)

        if note_path.exists():
            print("\nA note with this title already exists.")
            return

        content = get_note_content()
        note_path.write_text(content, encoding="utf-8")

        print("\nNote created successfully!")

    except ValueError as error:
        print(f"\nInvalid note title: {error}")

    except PermissionError:
        print("\nPermission denied. Unable to create the note.")

    except OSError as error:
        print(f"\nUnable to save the note: {error}")


def select_note(notes):
    if not notes:
        print("\nNo notes available.")
        return None

    try:
        choice = int(input("\nSelect a note number: ").strip())

        if not 1 <= choice <= len(notes):
            print("\nInvalid selection. Please choose a valid number.")
            return None

        return notes[choice - 1]

    except ValueError:
        print("\nInvalid input. Please enter a number.")
        return None


def view_note():
    print("\n--- View a Note ---")

    notes = display_notes()
    note_path = select_note(notes)

    if note_path is None:
        return

    try:
        content = note_path.read_text(encoding="utf-8")

        print(f"\n--- {note_path.stem} ---")
        print(content if content else "(This note is empty.)")
        print("-" * 30)

    except FileNotFoundError:
        print("\nThe selected note no longer exists.")

    except PermissionError:
        print("\nPermission denied. Unable to read the note.")

    except UnicodeError:
        print("\nUnable to decode the note content.")

    except OSError as error:
        print(f"\nUnable to read the note: {error}")


def edit_note():
    print("\n--- Edit a Note ---")

    notes = display_notes()
    note_path = select_note(notes)

    if note_path is None:
        return

    try:
        current_content = note_path.read_text(encoding="utf-8")

        print(f"\nCurrent content of '{note_path.stem}':")
        print(current_content if current_content else "(This note is empty.)")

        print("\nEnter the updated content.")
        print("Type END on a separate line to finish.\n")

        updated_content = get_note_content()
        note_path.write_text(updated_content, encoding="utf-8")

        print("\nNote updated successfully!")

    except FileNotFoundError:
        print("\nThe selected note no longer exists.")

    except PermissionError:
        print("\nPermission denied. Unable to edit the note.")

    except UnicodeError:
        print("\nUnable to decode the note content.")

    except OSError as error:
        print(f"\nUnable to update the note: {error}")


def main():
    if not initialize_notes():
        return

    print("Welcome to Notes Manager!")

    while True:
        print("\nWhat would you like to do?")
        print("1. Create a new note")
        print("2. View saved notes")
        print("3. Edit an existing note")
        print("4. Exit")

        choice = input("\nChoose an option (1-4): ").strip()

        if choice == "1":
            create_note()

        elif choice == "2":
            view_note()

        elif choice == "3":
            edit_note()

        elif choice == "4":
            print("\nThank you for using Notes Manager!")
            break

        else:
            print("\nInvalid option! Please choose between 1 and 4.")


if __name__ == "__main__":
    try:
        main()

    except (KeyboardInterrupt, EOFError):
        print("\n\nProgram interrupted. Goodbye!")
