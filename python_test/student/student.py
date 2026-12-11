import os
import mysql.connector
from dotenv import load_dotenv

# get the password from the .env file
load_dotenv()

# connect to MySQL
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password=os.getenv("MYSQL_PASSWORD")
)
mycursor = mydb.cursor()

# create the database and the student table
mycursor.execute("CREATE DATABASE IF NOT EXISTS student_db")
mycursor.execute("USE student_db")
mycursor.execute("CREATE TABLE IF NOT EXISTS student (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(255), address VARCHAR(255), age INT)")


def add_student(name, address, age):
    sql = "INSERT INTO student (name, address, age) VALUES (%s, %s, %s)"
    val = (name, address, age)
    mycursor.execute(sql, val)
    mydb.commit()
    print("Student added. ID:", mycursor.lastrowid)


def update_student(id, name, address, age):
    sql = "UPDATE student SET name = %s, address = %s, age = %s WHERE id = %s"
    val = (name, address, age, id)
    mycursor.execute(sql, val)
    mydb.commit()
    print(mycursor.rowcount, "student updated.")


def delete_student(id):
    sql = "DELETE FROM student WHERE id = %s"
    val = (id,)
    mycursor.execute(sql, val)
    mydb.commit()
    print(mycursor.rowcount, "student deleted.")


def show_students():
    mycursor.execute("SELECT * FROM student")
    myresult = mycursor.fetchall()
    for x in myresult:
        print(x)


def close_connection():
    mydb.close()
