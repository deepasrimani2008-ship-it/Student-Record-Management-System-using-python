import csv
def add_student():
    roll_no = input("Enter roll number: ")
    name = input("Enter student name: ")
    course = input("Enter course: ")
    age = input("Enter age: ")
    with open("students.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([roll_no, name, course, age])
    print("Student record added successfully.")
def view_students():
    try:
        with open("students.csv", "r") as file:
            reader = csv.reader(file)
            print("Student Records")
            print("----------------------------------------")
            for row in reader:
                print("Roll No:", row[0], "| Name:", row[1], "| Course:", row[2], "| Age:", row[3])
            print("----------------------------------------")
    except FileNotFoundError:
        print("Student record file not found.")
while True:
    print("\nStudent Record Management System")
    print("1. Add Student")
    print("2. View Students")
    print("3. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        print("Exiting program...")
        break
    else:
        print("Invalid choice\n")

        
