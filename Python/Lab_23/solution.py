import os

filename = "student_marks.txt"


# Create file with sample records if it doesn't exist
if not os.path.exists(filename):
    file = open(filename, "w")
    file.write("Aman,85\n")
    file.write("Riya,92\n")
    file.write("Karan,78\n")
    file.close()


# Function to store student details
def store_student(filename, name, marks):

    file = open(filename, "a")
    file.write(name + "," + str(marks) + "\n")
    file.close()

    print("Record saved successfully!")


# Function to display records and calculate average
def display_and_calculate_average(filename):

    if not os.path.exists(filename):
        print("File does not exist!")
        return

    file = open(filename, "r")

    total_marks = 0
    count = 0

    print("\n========== STUDENT MARKS LEDGER ==========")
    print("No.\tStudent Name\tMarks Obtained")
    print("------------------------------------------")

    for line in file:

        data = line.strip().split(",")

        name = data[0]
        marks = int(data[1])

        count += 1
        total_marks += marks

        print(count, "\t", name, "\t\t", marks)

    file.close()

    if count > 0:
        average = total_marks / count

        print("------------------------------------------")
        print("Total Students:", count)
        print("Total Marks:", total_marks)
        print("Class Average: {:.2f}".format(average))

    else:
        print("No student records found.")


# Main program
while True:

    print("\nSelect an operation:")
    print("1. Display Records & Class Average")
    print("2. Add & Store Student Marks")
    print("3. Exit")

    choice = input("\nEnter choice (1-3): ")

    if choice == "1":

        display_and_calculate_average(filename)

    elif choice == "2":

        name = input("Enter Student Name: ")

        try:
            marks = int(input("Enter Marks (0-100): "))

            if marks < 0 or marks > 100:
                print("Invalid marks! Enter marks between 0 and 100.")

            else:
                store_student(filename, name, marks)

        except ValueError:
            print("Please enter valid integer marks.")

    elif choice == "3":

        print("Thank you for using Student Marks Tool. Goodbye!")
        break

    else:
        print("Invalid choice! Please select 1, 2 or 3.")