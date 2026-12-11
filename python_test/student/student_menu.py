from student import add_student, update_student, delete_student, show_students, close_connection

while True:
    print("\n----- Student Menu -----")
    print("1. Add student")
    print("2. Update student")
    print("3. Delete student")
    print("4. Show all students")
    print("5. Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter name: ")
        address = input("Enter address: ")
        age = int(input("Enter age: "))
        add_student(name, address, age)

    elif choice == "2":
        id = int(input("Enter student ID to update: "))
        name = input("Enter new name: ")
        address = input("Enter new address: ")
        age = int(input("Enter new age: "))
        update_student(id, name, address, age)

    elif choice == "3":
        id = int(input("Enter student ID to delete: "))
        delete_student(id)

    elif choice == "4":
        show_students()

    elif choice == "5":
        close_connection()
        print("Goodbye!")
        break

    else:
        print("Wrong choice, try again.")
