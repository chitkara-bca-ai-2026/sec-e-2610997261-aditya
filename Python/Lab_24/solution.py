import csv


def read_all_students(filename):
    """Read and display every student record in a table."""
    try:
        with open(filename, "r", newline="") as file:
            reader = csv.DictReader(file)

            print(f"{'Roll No':<10} {'Name':<20} {'Subject':<20} {'Marks':>5}")
            print("-" * 60)

            found_students = False

            for row in reader:
                found_students = True
                print(
                    f"{row['RollNo']:<10} "
                    f"{row['Name']:<20} "
                    f"{row['Subject']:<20} "
                    f"{row['Marks']:>5}"
                )

            if not found_students:
                print("No student records found.")

    except FileNotFoundError:
        print(f"Error: '{filename}' was not found.")


def filter_students_above_threshold(filename, threshold=50):
    """Display students whose marks are strictly greater than the threshold."""
    try:
        with open(filename, "r", newline="") as file:
            reader = csv.DictReader(file)

            print(f"\nStudents scoring more than {threshold}:")
            print(f"{'Roll No':<10} {'Name':<20} {'Subject':<20} {'Marks':>5}")
            print("-" * 60)

            count = 0

            for row in reader:
                marks = int(row["Marks"])

                if marks > threshold:
                    count += 1
                    print(
                        f"{row['RollNo']:<10} "
                        f"{row['Name']:<20} "
                        f"{row['Subject']:<20} "
                        f"{marks:>5}"
                    )

            if count == 0:
                print("No students scored above the threshold.")

            print(f"Total students above {threshold}: {count}")

    except FileNotFoundError:
        print(f"Error: '{filename}' was not found.")
    except ValueError:
        print("Error: A marks value in the CSV file is not a valid integer.")


def main():
    filename = "students_data.csv"

    while True:
        print("\n--- Student Result Analysis System ---")
        print("1. Display all students")
        print("2. Filter students with marks above 50")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            read_all_students(filename)
        elif choice == "2":
            filter_students_above_threshold(filename, 50)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()