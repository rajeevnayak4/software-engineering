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

# create the database and use it
mycursor.execute("CREATE DATABASE IF NOT EXISTS test_db")
mycursor.execute("USE test_db")

# delete the old tables so we start fresh every time
mycursor.execute("DROP TABLE IF EXISTS orders")
mycursor.execute("DROP TABLE IF EXISTS customers")

# create the customers table
mycursor.execute("CREATE TABLE customers (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(255), address VARCHAR(255))")

# add the customers
sql = "INSERT INTO customers (name, address) VALUES (%s, %s)"
val = [
  ('Peter', 'Lowstreet 4'),
  ('Amy', 'Apple st 652'),
  ('Hannah', 'Mountain 21'),
  ('Michael', 'Valley 345'),
  ('Sandy', 'Ocean blvd 2'),
  ('Betty', 'Green Grass 1'),
  ('Richard', 'Sky st 331'),
  ('Susan', 'One way 98'),
  ('Vicky', 'Yellow Garden 2'),
  ('Ben', 'Park Lane 38'),
  ('William', 'Central st 954'),
  ('Chuck', 'Main Road 989'),
  ('Viola', 'Sideway 1633')
]
mycursor.executemany(sql, val)
mydb.commit()
print(mycursor.rowcount, "customers were inserted.")

# create the orders table (customer_id is the id from the customers table)
mycursor.execute("CREATE TABLE orders (id INT AUTO_INCREMENT PRIMARY KEY, customer_id INT, order_date DATE, FOREIGN KEY (customer_id) REFERENCES customers(id))")

# add some orders
sql = "INSERT INTO orders (customer_id, order_date) VALUES (%s, %s)"
val = [
  (1, '2026-01-05'),
  (3, '2026-01-12'),
  (2, '2026-02-03'),
  (1, '2026-02-18'),
  (5, '2026-03-07'),
  (8, '2026-03-22'),
  (10, '2026-04-09'),
  (13, '2026-04-30')
]
mycursor.executemany(sql, val)
mydb.commit()
print(mycursor.rowcount, "orders were inserted.")

# join the two tables to see the customer name for each order
mycursor.execute("SELECT orders.id, customers.name, orders.order_date FROM orders INNER JOIN customers ON orders.customer_id = customers.id ORDER BY orders.id")
myresult = mycursor.fetchall()

print("\nOrderID, CustomerName, OrderDate")
for x in myresult:
  print(x[0], x[1], x[2])

mydb.close()
