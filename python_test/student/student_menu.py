from db import get_connection
from student import add_student, create_student_table, delete_student, get_all_students, update_student

conn = get_connection("student_db")
create_student_table(conn)

while True:
    print("\n===== Student Menu =====")
    print("1. Add student")
    print("2. Update student")
    print("3. Delete student")
    print("4. Show all students")
    print("5. Exit")
    choice = input("Choose an option (1-5): ")

    if choice == "1":
        name = input("Name: ")
        address = input("Address: ")
        age = int(input("Age: "))
        new_id = add_student(conn, name, address, age)
        print("Student added with ID", new_id)

    elif choice == "2":
        student_id = int(input("ID of the student to update: "))
        name = input("New name: ")
        address = input("New address: ")
        age = int(input("New age: "))
        if update_student(conn, student_id, name, address, age):
            print("Student updated.")
        else:
            print("No student with that ID.")

    elif choice == "3":
        student_id = int(input("ID of the student to delete: "))
        if delete_student(conn, student_id):
            print("Student deleted.")
        else:
            print("No student with that ID.")

    elif choice == "4":
        students = get_all_students(conn)
        if not students:
            print("No students yet.")
        for student in students:
            print(student)

    elif choice == "5":
        break

    else:
        print("Invalid choice, please pick 1-5.")

conn.close()
print("Connection closed. Goodbye!")
