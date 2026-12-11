# Python and MySQL

My practice with connecting Python to a MySQL database.

- `main.py` - creates a customers table and an orders table, then joins them
- `student/` - student CRUD activity (add, update, delete and show students) with a menu

## How to run

Install the packages:

```
pip3 install mysql-connector-python python-dotenv
```

Make a `.env` file in this folder with your MySQL password:

```
MYSQL_PASSWORD=your_password
```

Run the programs:

```
python3 main.py

cd student
python3 student_menu.py
```
