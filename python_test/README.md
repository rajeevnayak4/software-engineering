# python_test

Beginner practice with Python and MySQL.

## Files

- `db.py` – connects to MySQL (creates the database if it doesn't exist); `student/` has its own copy
- `main.py` – `customers` and `orders` tables in `test_db`, joined to show who placed each order
- `student/student.py` – the `student` table and the add, update, delete and show functions
- `student/student_menu.py` – a menu to add, update, delete and show students in `student_db`
- `.env.example` – copy this to `.env` and fill in your MySQL password
- `requirements.txt` – the Python packages you need

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env      # then put your MySQL password in .env
```

Make sure your MySQL server is running.

## Run

```bash
python3 main.py           # customers and orders
cd student && python3 student_menu.py   # student menu
```
