
import json
import os

# Load data from file
def load_data(filename):
    if os.path.exists(filename):
        with open(filename, "r") as file:
            return json.load(file)
    return []


# Save data to file
def save_data(filename, data):
    with open(filename, "w") as file:
        json.dump(data, file, indent=4)


students = load_data("students.json")
internships = load_data("internships.json")
attendance = load_data("attendance.json")
marks = load_data("marks.json")


# Add Student
def add_student():
    sid = input("Enter Student ID: ")

    for s in students:
        if s["id"] == sid:
            print("Student already exists!")
            return

    name = input("Enter Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")
    email = input("Enter Email: ")

    student = {
        "id": sid,
        "name": name,
        "age": age,
        "course": course,
        "email": email
    }

    students.append(student)
    save_data("students.json", students)

    print("Student added successfully!")


# View Students
def view_students():
    if len(students) == 0:
        print("No students found!")
    else:
        for s in students:
            print(s)


# Search Student
def search_student():
    sid = input("Enter Student ID: ")

    for s in students:
        if s["id"] == sid:
            print(s)
            return

    print("Student not found!")


# Update Student
def update_student():
    sid = input("Enter Student ID: ")

    for s in students:
        if s["id"] == sid:
            s["name"] = input("Enter New Name: ")
            s["age"] = input("Enter New Age: ")
            s["course"] = input("Enter New Course: ")
            s["email"] = input("Enter New Email: ")

            save_data("students.json", students)
            print("Student updated!")
            return

    print("Student not found!")


# Delete Student
def delete_student():
    sid = input("Enter Student ID: ")

    for s in students:
        if s["id"] == sid:
            students.remove(s)
            save_data("students.json", students)
            print("Student deleted!")
            return

    print("Student not found!")


# Main Menu
while True:

    print("\nSTUDENT AND INTERNSHIP MANAGEMENT SYSTEM")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("Thank you for using the system!")
        break

    else:
        print("Invalid choice!")
