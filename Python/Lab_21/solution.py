from pathlib import Path


def get_document_statistics(filename):
    """Return (line_count, word_count, char_count) for a text file."""
    path = Path(filename)
    if not path.is_file():
        raise FileNotFoundError(f"Document not found: {filename}")

    with path.open("r", encoding="utf-8") as document:
        lines = document.readlines()

    line_count = len(lines)
    word_count = sum(len(line.split()) for line in lines)
    char_count = sum(len(line) for line in lines)
    return line_count, word_count, char_count


def display_document(filename):
    """Print a text document with one-based line numbers."""
    path = Path(filename)
    if not path.is_file():
        raise FileNotFoundError(f"Document not found: {filename}")

    with path.open("r", encoding="utf-8") as document:
        for line_number, line in enumerate(document, start=1):
            print(f"{line_number:>3} | {line.rstrip(chr(10)).rstrip(chr(13))}")


def main():
    filename = "document.txt"

    while True:
        print("\nSelect an operation:")
        print("1. Calculate Document Statistics")
        print("2. Display Document Content")
        print("3. Exit")
        choice = input("Enter choice (1-3): ").strip()

        if choice == "1":
            try:
                line_count, word_count, char_count = get_document_statistics(filename)
                print("\n---------- DOCUMENT REPORT ----------")
                print(f"Target File       : {filename}")
                print(f"Total Lines       : {line_count}")
                print(f"Total Words       : {word_count}")
                print(f"Total Characters  : {char_count}")
                print("--------------------------------------")
            except (OSError, UnicodeError) as error:
                print(f"Error: {error}")
        elif choice == "2":
            try:
                print(f"\n--- Document Preview ({filename}) ---")
                display_document(filename)
            except (OSError, UnicodeError) as error:
                print(f"Error: {error}")
        elif choice == "3":
            print("Thank you for using Document Statistics Analyzer. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
