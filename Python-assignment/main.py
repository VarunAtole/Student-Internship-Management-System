
import json
import os

# Function to load data from JSON file
def load_data(filename):
    if os.path.exists(filename):
        try:
            with open(filename, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return []
    return []


# Function to save data in JSON file
def save_data(filename, data):
    with open(filename, "w") as file:
        json.dump(data, file, indent=4)


# Load all records
students = load_data("students.json")
internships = load_data("internships.json")
attendance = load_data("attendance.json")
marks = load_data("marks.json")


# 1. Student Registration
def add_student():
    sid = input("Enter Student ID: ")

    for s in students:
        if s["id"] == sid:
            print("Student ID already exists!")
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

    print("Student registered successfully!")


# 2. View Students
def view_students():
    if not students:
        print("No students found!")
        return

    for s in students:
        print(s)


# 3. Search Student
def search_student():
    sid = input("Enter Student ID: ")

    for s in students:
        if s["id"] == sid:
            print(s)
            return

    print("Student not found!")


# 4. Update Student
def update_student():
    sid = input("Enter Student ID: ")

    for s in students:
        if s["id"] == sid:
            s["name"] = input("Enter New Name: ")
            s["age"] = input("Enter New Age: ")
            s["course"] = input("Enter New Course: ")
            s["email"] = input("Enter New Email: ")

            save_data("students.json", students)
            print("Student updated successfully!")
            return

    print("Student not found!")


# 5. Delete Student
def delete_student():
    sid = input("Enter Student ID: ")

    for s in students:
        if s["id"] == sid:
            students.remove(s)
            save_data("students.json", students)
            print("Student deleted successfully!")
            return

    print("Student not found!")


# 6. Internship Registration
def add_internship():
    sid = input("Enter Student ID: ")

    for s in students:
        if s["id"] == sid:
            company = input("Enter Company Name: ")
            program = input("Enter Internship Program: ")

            internship = {
                "student_id": sid,
                "company": company,
                "program": program
            }

            internships.append(internship)
            save_data("internships.json", internships)
            print("Internship registered successfully!")
            return

    print("Student not found! Register student first.")


# 7. Attendance Management
def add_attendance():
    sid = input("Enter Student ID: ")

    for s in students:
        if s["id"] == sid:
            date = input("Enter Date: ")
            status = input("Enter Present/Absent: ").capitalize()

            if status not in ["Present", "Absent"]:
                print("Invalid attendance status!")
                return

            record = {
                "student_id": sid,
                "date": date,
                "status": status
            }

            attendance.append(record)
            save_data("attendance.json", attendance)
            print("Attendance saved successfully!")
            return

    print("Student not found!")


# 8. Marks Management
def add_marks():
    sid = input("Enter Student ID: ")

    for s in students:
        if s["id"] == sid:
            subject = input("Enter Subject: ")

            try:
                score = float(input("Enter Marks (0-100): "))

                if score < 0 or score > 100:
                    print("Marks must be between 0 and 100!")
                    return

            except ValueError:
                print("Please enter valid marks!")
                return

            record = {
                "student_id": sid,
                "subject": subject,
                "marks": score
            }

            marks.append(record)
            save_data("marks.json", marks)
            print("Marks saved successfully!")
            return

    print("Student not found!")


# 9. View Internship Records
def view_internships():
    for i in internships:
        print(i)

    if not internships:
        print("No internship records found!")


# 10. View Attendance
def view_attendance():
    for a in attendance:
        print(a)

    if not attendance:
        print("No attendance records found!")


# 11. View Marks
def view_marks():
    for m in marks:
        print(m)

    if not marks:
        print("No marks records found!")


# Main Menu
while True:

    print("\n===== STUDENT & INTERNSHIP MANAGEMENT SYSTEM =====")
    print("1. Student Registration")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Internship Registration")
    print("7. Add Attendance")
    print("8. Add Marks")
    print("9. View Internships")
    print("10. View Attendance")
    print("11. View Marks")
    print("12. Exit")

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
        add_internship()

    elif choice == "7":
        add_attendance()

    elif choice == "8":
        add_marks()

    elif choice == "9":
        view_internships()

    elif choice == "10":
        view_attendance()

    elif choice == "11":
        view_marks()

    elif choice == "12":
        print("Thank you for using the system!")
        break

    else:
        print("Invalid choice! Please try again.")
