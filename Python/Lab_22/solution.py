from pathlib import Path


def search_keyword(filename, keyword):
    """Find a keyword in a document and return matching lines and total matches."""
    path = Path(filename)
    if not path.is_file():
        raise FileNotFoundError(f"Document not found: {filename}")

    search_term = keyword.lower()
    matches = []
    total_occurrences = 0

    with path.open("r", encoding="utf-8") as document:
        for line_number, line in enumerate(document, start=1):
            occurrence_count = line.lower().count(search_term)
            if occurrence_count:
                matches.append((line_number, line.rstrip("\r\n"), occurrence_count))
                total_occurrences += occurrence_count

    return matches, total_occurrences


def display_document(filename):
    """Display the complete document with line numbers."""
    path = Path(filename)
    if not path.is_file():
        raise FileNotFoundError(f"Document not found: {filename}")

    with path.open("r", encoding="utf-8") as document:
        for line_number, line in enumerate(document, start=1):
            print(f"{line_number:>3} | {line.rstrip(chr(10)).rstrip(chr(13))}")


def main():
    filename = "report.txt"

    while True:
        print("\nSelect an operation:")
        print("1. Search Keyword in Document")
        print("2. View Full Document")
        print("3. Exit")
        choice = input("Enter choice (1-3): ").strip()

        if choice == "1":
            keyword = input("Enter keyword to search: ").strip()
            if not keyword:
                print("Please enter a keyword to search.")
                continue

            try:
                matches, total = search_keyword(filename, keyword)
                print(f"\n--- Search Results for '{keyword}' ---")
                if matches:
                    for line_number, line, count in matches:
                        print(f"Line {line_number} ({count} match{'es' if count != 1 else ''}): {line}")
                    print(f"\n[FOUND] Total occurrences of '{keyword}': {total}")
                else:
                    print(f"No matches found for '{keyword}'.")
            except (OSError, UnicodeError) as error:
                print(f"Error: {error}")
        elif choice == "2":
            try:
                print(f"\n--- Full Report Document ({filename}) ---")
                display_document(filename)
            except (OSError, UnicodeError) as error:
                print(f"Error: {error}")
        elif choice == "3":
            print("Thank you for using Keyword Search Utility. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
