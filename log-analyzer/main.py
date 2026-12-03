from collections import Counter
from datetime import date, time
from pathlib import Path
import re

LOG_FILE = Path("app.log")
ERROR_FILE = Path("ERROR.log")

VALID_TYPES = ("ERROR", "INFO", "WARNING", "DEBUG")

SAMPLE_LOGS = (
    "2026-12-01 09:15:00 INFO Application started",
    "2026-12-01 09:20:12 WARNING Configuration file is missing",
    "2026-12-02 10:05:30 ERROR Database connection failed",
    "2026-12-02 10:07:45 ERROR Request processing failed",
    "2026-12-03 11:30:00 DEBUG Cache lookup completed",
    "2026-12-03 12:00:00 INFO Application is running",
)


def validate_date(value):
    """Validate a date using the exact YYYY-MM-DD format."""
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        raise ValueError("Date must use the YYYY-MM-DD format.")

    try:
        return date.fromisoformat(value)
    except ValueError as error:
        raise ValueError("Date is not a valid calendar date.") from error


def validate_time(value):
    """Validate a time using the exact HH:MM:SS format."""
    if not re.fullmatch(r"\d{2}:\d{2}:\d{2}", value):
        raise ValueError("Time must use the HH:MM:SS format.")

    try:
        return time.fromisoformat(value)
    except ValueError as error:
        raise ValueError("Time is not a valid time.") from error


def validate_log_entry(line, line_number):
    """Parse and validate one log line."""
    parts = line.strip().split(maxsplit=3)

    if len(parts) != 4:
        raise ValueError(f"Line {line_number}: expected date, time, type, and message.")

    date_text, time_text, log_type, message = parts

    try:
        validate_date(date_text)
    except ValueError as error:
        raise ValueError(f"Line {line_number}: invalid date: {error}") from error

    try:
        validate_time(time_text)
    except ValueError as error:
        raise ValueError(f"Line {line_number}: invalid time: {error}") from error

    if log_type not in VALID_TYPES:
        allowed_types = ", ".join(VALID_TYPES)
        raise ValueError(
            f"Line {line_number}: invalid type '{log_type}'. "
            f"Allowed types: {allowed_types}."
        )

    if not message.strip():
        raise ValueError(f"Line {line_number}: message cannot be empty.")

    return {
        "date": date_text,
        "time": time_text,
        "type": log_type,
        "message": message,
        "line_number": line_number,
        "raw": line.rstrip("\r\n"),
    }


def read_log_file(file_path):
    """Read a log file and return valid records and validation errors."""
    path = Path(file_path)

    with path.open("r", encoding="utf-8") as file:
        lines = file.readlines()

    records = []
    errors = []

    for line_number, line in enumerate(lines, start=1):
        if not line.strip():
            errors.append(f"Line {line_number}: empty lines are not allowed.")
            continue

        try:
            records.append(validate_log_entry(line, line_number))
        except ValueError as error:
            errors.append(str(error))

    return records, errors


def print_validation_errors(errors, file_path):
    """Display all validation errors found in a file."""
    if errors:
        print(f"\nValidation errors in '{file_path}':")
        for error in errors:
            print(f"- {error}")


def initialize_log_file(file_path=LOG_FILE):
    """Create the main log file with sample records when it does not exist."""
    path = Path(file_path)

    if not path.exists():
        with path.open("w", encoding="utf-8", newline="\n") as file:
            file.write("\n".join(SAMPLE_LOGS) + "\n")
        print(f"Created sample log file: {path}")


def get_non_empty_input(prompt):
    """Read a non-empty value from the user."""
    value = input(prompt).strip()

    if not value:
        raise ValueError("This value cannot be empty.")

    return value


def get_log_details():
    """Collect and validate the fields required for a new log entry."""
    log_date = get_non_empty_input("Date (YYYY-MM-DD): ")
    validate_date(log_date)

    log_time = get_non_empty_input("Time (HH:MM:SS): ")
    validate_time(log_time)

    log_type = get_non_empty_input("Type (ERROR / INFO / WARNING / DEBUG): ").upper()

    if log_type not in VALID_TYPES:
        raise ValueError(f"Invalid type. Choose one of: {', '.join(VALID_TYPES)}.")

    message = get_non_empty_input("Message: ")

    return f"{log_date} {log_time} {log_type} {message}"


def add_log(file_path=LOG_FILE):
    """Append a validated log entry to the main log file."""
    path = Path(file_path)

    try:
        _, errors = read_log_file(path)
        if errors:
            print_validation_errors(errors, path)
            print("The file was not modified. Fix its invalid lines first.")
            return

        entry = get_log_details()

        with path.open("a", encoding="utf-8", newline="\n") as file:
            file.write(entry + "\n")

        print("Log entry added successfully.")

    except FileNotFoundError:
        print(f"File not found: {path}")
    except PermissionError:
        print(f"Permission denied: {path}")
    except IsADirectoryError:
        print(f"The specified path is a directory: {path}")
    except UnicodeError as error:
        print(f"Encoding error while accessing '{path}': {error}")
    except OSError as error:
        print(f"File operation failed: {error}")
    except ValueError as error:
        print(f"Invalid input: {error}")


def display_records(records, file_path):
    """Print log records in a readable format."""
    print(f"\nLogs in '{file_path}':")

    if not records:
        print("No valid log entries found.")
        return

    for record in records:
        print(
            f"{record['line_number']:>4}. "
            f"{record['date']} {record['time']} "
            f"{record['type']} {record['message']}"
        )


def read_logs(file_path=LOG_FILE):
    """Read and display all valid records from a log file."""
    try:
        records, errors = read_log_file(file_path)
        display_records(records, file_path)
        print_validation_errors(errors, file_path)
        print(f"\nValid records: {len(records)} | Invalid lines: {len(errors)}")
    except FileNotFoundError:
        print(f"File not found: {file_path}")
    except PermissionError:
        print(f"Permission denied: {file_path}")
    except IsADirectoryError:
        print(f"The specified path is a directory: {file_path}")
    except UnicodeError as error:
        print(f"Encoding error while reading '{file_path}': {error}")
    except OSError as error:
        print(f"File operation failed: {error}")


def read_two_files(main_file_path=LOG_FILE):
    """Read and display records from two separately specified log files."""
    first_path = input(
        f"First file path (press Enter for {main_file_path}): "
    ).strip() or str(main_file_path)
    second_path = input("Second file path: ").strip()

    if not second_path:
        print("The second file path cannot be empty.")
        return

    for file_path in (first_path, second_path):
        read_logs(file_path)


def edit_log(file_path=LOG_FILE):
    """Edit a log record selected by its physical line number."""
    path = Path(file_path)

    try:
        records, errors = read_log_file(path)

        if errors:
            print_validation_errors(errors, path)
            print("The file was not modified. Fix its invalid lines first.")
            return

        display_records(records, path)

        if not records:
            return

        line_number = int(input("\nEnter the line number to edit: "))
        selected_record = next(
            (record for record in records if record["line_number"] == line_number),
            None,
        )

        if selected_record is None:
            print("No log entry exists with that line number.")
            return

        print("\nEnter the replacement log details:")
        replacement = get_log_details()

        with path.open("r", encoding="utf-8") as file:
            lines = file.readlines()

        lines[line_number - 1] = replacement + "\n"

        with path.open("w", encoding="utf-8", newline="\n") as file:
            file.writelines(lines)

        print("Log entry updated successfully.")

    except ValueError as error:
        print(f"Invalid input: {error}")
    except FileNotFoundError:
        print(f"File not found: {path}")
    except PermissionError:
        print(f"Permission denied: {path}")
    except IsADirectoryError:
        print(f"The specified path is a directory: {path}")
    except UnicodeError as error:
        print(f"Encoding error while editing '{path}': {error}")
    except OSError as error:
        print(f"File operation failed: {error}")


def count_logs_by_type(file_path=LOG_FILE):
    """Count log entries by type for a user-selected date."""
    try:
        target_date = get_non_empty_input("Enter date (YYYY-MM-DD): ")
        validate_date(target_date)

        records, errors = read_log_file(file_path)
        print_validation_errors(errors, file_path)

        counts = Counter(
            record["type"] for record in records if record["date"] == target_date
        )

        print(f"\nLog statistics for {target_date}:")
        for log_type in VALID_TYPES:
            print(f"{log_type:<8}: {counts[log_type]}")

        print(f"TOTAL   : {sum(counts.values())}")

    except ValueError as error:
        print(f"Invalid input: {error}")
    except FileNotFoundError:
        print(f"File not found: {file_path}")
    except PermissionError:
        print(f"Permission denied: {file_path}")
    except IsADirectoryError:
        print(f"The specified path is a directory: {file_path}")
    except UnicodeError as error:
        print(f"Encoding error while reading '{file_path}': {error}")
    except OSError as error:
        print(f"File operation failed: {error}")


def find_day_with_most_errors(file_path=LOG_FILE):
    """Find the date with the highest number of ERROR records."""
    try:
        records, errors = read_log_file(file_path)
        print_validation_errors(errors, file_path)

        error_counts = Counter(
            record["date"] for record in records if record["type"] == "ERROR"
        )

        if not error_counts:
            print("No ERROR records were found.")
            return

        highest_count = max(error_counts.values())
        busiest_dates = sorted(
            log_date
            for log_date, count in error_counts.items()
            if count == highest_count
        )

        print(f"\nHighest number of errors: {highest_count}")
        for log_date in busiest_dates:
            print(log_date)

    except FileNotFoundError:
        print(f"File not found: {file_path}")
    except PermissionError:
        print(f"Permission denied: {file_path}")
    except IsADirectoryError:
        print(f"The specified path is a directory: {file_path}")
    except UnicodeError as error:
        print(f"Encoding error while reading '{file_path}': {error}")
    except OSError as error:
        print(f"File operation failed: {error}")


def export_error_logs(file_path=LOG_FILE, output_path=ERROR_FILE):
    """Export all valid ERROR records to a separate file."""
    try:
        records, errors = read_log_file(file_path)
        print_validation_errors(errors, file_path)

        error_records = [
            record["raw"] for record in records if record["type"] == "ERROR"
        ]

        with Path(output_path).open("w", encoding="utf-8", newline="\n") as file:
            if error_records:
                file.write("\n".join(error_records) + "\n")

        print(f"Exported {len(error_records)} ERROR records " f"to '{output_path}'.")

    except FileNotFoundError:
        print(f"File not found: {file_path}")
    except PermissionError:
        print(f"Permission denied while accessing a file: {file_path}")
    except IsADirectoryError:
        print("A file path points to a directory.")
    except UnicodeError as error:
        print(f"Encoding error: {error}")
    except OSError as error:
        print(f"File operation failed: {error}")


def print_menu():
    """Display the application menu."""
    print("\n" + "=" * 42)
    print("             LOG ANALYZER")
    print("=" * 42)
    print("1. Add a new log")
    print("2. Read logs")
    print("3. Read two log files")
    print("4. Edit a log entry")
    print("5. Count logs by type on a date")
    print("6. Find the day with the most errors")
    print("7. Export ERROR logs")
    print("0. Exit")
    print("=" * 42)


def main():
    """Run the Log Analyzer application."""
    print("Welcome to Log Analyzer!")

    try:
        main_file_path = input(
            f"Main log file path (press Enter for {LOG_FILE}): "
        ).strip() or str(LOG_FILE)
        initialize_log_file(main_file_path)

        while True:
            print_menu()
            choice = input("Choose an option: ").strip()

            if choice == "1":
                add_log(main_file_path)
            elif choice == "2":
                read_logs(main_file_path)
            elif choice == "3":
                read_two_files(main_file_path)
            elif choice == "4":
                edit_log(main_file_path)
            elif choice == "5":
                count_logs_by_type(main_file_path)
            elif choice == "6":
                find_day_with_most_errors(main_file_path)
            elif choice == "7":
                export_error_logs(main_file_path)
            elif choice == "0":
                print("Goodbye!")
                break
            else:
                print("Invalid option. Choose a number from 0 to 7.")

    except (KeyboardInterrupt, EOFError):
        print("\nProgram interrupted. Goodbye!")
    except (PermissionError, OSError) as error:
        print(f"Unable to initialize the application: {error}")


if __name__ == "__main__":
    main()
