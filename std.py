import os

FILENAME = "students.txt"

# Add Student
def add_student():
    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")
    dept = input("Enter Department: ")

    with open(FILENAME, "a") as file:
        file.write(roll + "," + name + "," + dept + "\n")

    print("Student record added successfully!\n")


# View All Students
def view_students():
    if not os.path.exists(FILENAME):
        print("No records found.\n")
        return

    with open(FILENAME, "r") as file:
        records = file.readlines()

        if not records:
            print("No records found.\n")
            return

        print("\n--- Student Records ---")
        for record in records:
            roll, name, dept = record.strip().split(",")
            print("Roll:", roll, "| Name:", name, "| Dept:", dept)
        print()


# Search Student
def search_student():
    roll_to_search = input("Enter Roll Number to search: ")
    found = False

    with open(FILENAME, "r") as file:
        for record in file:
            roll, name, dept = record.strip().split(",")
            if roll == roll_to_search:
                print("Record Found:")
                print("Roll:", roll, "| Name:", name, "| Dept:", dept)
                found = True
                break

    if not found:
        print("Record not found.\n")


# Delete Student
def delete_student():
    roll_to_delete = input("Enter Roll Number to delete: ")
    lines = []
    found = False

    with open(FILENAME, "r") as file:
        lines = file.readlines()

    with open(FILENAME, "w") as file:
        for line in lines:
            roll, name, dept = line.strip().split(",")
            if roll != roll_to_delete:
                file.write(line)
            else:
                found = True

    if found:
        print("Record deleted successfully!\n")
    else:
        print("Record not found.\n")

# Update Student
def update_student():
    roll_to_update = input("Enter Roll Number to update: ")
    lines = []
    found = False

    with open(FILENAME, "r") as file:
        lines = file.readlines()

    with open(FILENAME, "w") as file:
        for line in lines:
            roll, name, dept = line.strip().split(",")
            if roll == roll_to_update:
                print("Enter new details:")
                new_name = input("Enter New Name: ")
                new_dept = input("Enter New Department: ")
                file.write(roll + "," + new_name + "," + new_dept + "\n")
                found = True
            else:
                file.write(line)

    if found:
        print("Record updated successfully!\n")
    else:
        print("Record not found.\n")


# Main Menu
while True:
    print("====== Student Record Management System ======")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. update student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        update_student()
    elif choice == "6":
        print("Exiting program...")
        break
    else:
        print("Invalid choice. Try again.\n")
