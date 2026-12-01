# BMI Calculator

weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in meters: "))
bmi = weight/(height*height)

if bmi < 18.5:
    print("Underweight")
elif bmi >= 18.5 and bmi < 25:
    print("Normal weight")
elif bmi >= 25 and bmi < 30:
    print("Overweight")
else:
    print("Obese")

    print("Your BMI is ", bmi)



# Grade Classifier

raw_scores = input("Enter the scores seperated by commas ") 
cleaned_scores = raw_scores.replace("[", "").replace("]", "") 
scores = [float(s) for s in cleaned_scores.split(",") if s and not s.isspace()]   # Converts string to list of floats

student_grades = []

for score in scores:
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    elif score >= 60:
        grade = "D"
    else:
        grade = "F"
    student_grades.append([score, grade])

for score, grade in student_grades:
    print(f"Score: {score:.1f}, Grade: {grade}")




# Simple Book Management System

books = []
error_msg = "Invalid input. Please use ADD, REMOVE, or SEARCH followed by the book title and author."


def find_book(title):
    for book in books:
        if book["title"].lower() == title.lower():
            return book
    return None


while True:
    cmd = input("Enter command (ADD title, author / REMOVE title / SEARCH title / EXIT): ")

    if cmd.upper() == "EXIT":
        break

    if cmd[:4].upper() == "ADD " and "," in cmd[4:]:
        title, author = cmd[4:].split(",", 1)
        if author.startswith(" "):
            author = author[1:]

        if title == "" or title.isspace() or author == "" or author.isspace():
            print(error_msg)
        elif find_book(title) is not None:
            print("Book already exists.")
        else:
            books.append({"title": title, "author": author})
            print(f"Book added: {title} by {author}")

    elif cmd[:7].upper() == "REMOVE " and cmd[7:] != "" and not cmd[7:].isspace():
        book = find_book(cmd[7:])
        if book is not None:
            books.remove(book)
            print(f"Book removed: {book['title']}")
        else:
            print("Book not found")

    elif cmd[:7].upper() == "SEARCH " and cmd[7:] != "" and not cmd[7:].isspace():
        book = find_book(cmd[7:])
        if book is not None:
            print(f"Book found: {book['title']} by {book['author']}")
        else:
            print("Book not found")

    else:
        print(error_msg)





# Expense Tracker

expense_db = {
    'Food': [],
    'Utilities': [],
    'Entertainment': [],
    'Transportation': [],
    'Healthcare': [] 
}


def find_category(name): #checking if the following category is valid
    cleaned = name.replace(" ", "").capitalize()  #replacing spaces and capitalizing the first letter
    if cleaned in expense_db:
        return cleaned
    return None   


def add_expense(category, amount_text): #adding the amount
    valid_cat = find_category(category)
    if valid_cat is None:
        print("Invalid category. Choose from: Food, Utilities, Entertainment, Transportation, Healthcare.")
        return 

    try:
        amount = float(amount_text)  #converting the amount to float
        if amount <= 0:  #checking if the amount is greater than 0
            print("Amount must be greater than 0.")
            return
        expense_db[valid_cat].append(amount)
        print(f"Added ${amount:.2f} to {valid_cat}.")
    except ValueError: #checking if the amount is a valid number
        print("Invalid amount. Please enter a numeric value.")


def category_total(category): 
    valid_cat = find_category(category)
    if valid_cat is None:
        print("Invalid category. Choose from: Food, Utilities, Entertainment, Transportation, Healthcare.")
        return None

    total = sum(expense_db[valid_cat]) #adding the total expenses for the category
    print(f"Total for {valid_cat}: ${total:.2f}")
    return total


def all_totals_and_averages(): #to show total and average for all categories
    for category, expenses in expense_db.items():
        total = sum(expenses)
        avg = total / len(expenses) if len(expenses) > 0 else 0
        print(f"{category}: Total = ${total:.2f}, Average = ${avg:.2f}")


while True: #runs untill the user exits 
    cmd = input("Enter command (ADD category, amount / TOTAL category / AVG [category] / EXIT): ")

    if cmd.replace(" ", "").upper() == "EXIT": #exits the program
        print("Goodbye!")
        break

    if cmd.replace(" ", "").upper() == "AVG":
        all_totals_and_averages()
        continue

    if " " not in cmd: #checks if the command is valid
        print("Invalid command. Try: ADD category, amount | TOTAL category | AVG | EXIT")
        continue

    action, details = cmd.split(" ", 1) #splits the command into action and details
    action = action.upper() #converts the action to uppercase

    if action == "ADD" and "," in details: #checks if the action is ADD and if the details contain a comma
        category, amount_text = details.split(",", 1) #splits the details into category and amount
        add_expense(category, amount_text)
    elif action == "TOTAL":
        category_total(details)
    elif action == "AVG":
        valid_cat = find_category(details)
        if valid_cat is None:
            print("Invalid category. Choose from: Food, Utilities, Entertainment, Transportation, Healthcare.")
        else:
            expenses = expense_db[valid_cat]
            avg = sum(expenses) / len(expenses) if len(expenses) > 0 else 0
            print(f"Average for {valid_cat}: ${avg:.2f}")
    else:
        print("Invalid command. Try: ADD category, amount | TOTAL category | AVG | EXIT")
