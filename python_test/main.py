from db import get_connection


def create_customers_table(cursor):
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            id      INT AUTO_INCREMENT PRIMARY KEY,
            name    VARCHAR(255) NOT NULL,
            address VARCHAR(255) NOT NULL
        )
    """)


def add_customers(cursor):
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
    cursor.executemany(sql, val)
    return cursor.rowcount


def show_customers(cursor):
    cursor.execute("SELECT id, name, address FROM customers")
    for row in cursor.fetchall():
        print(row)


def create_orders_table(cursor):
    # customer_id links each order to a row in the customers table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id          INT AUTO_INCREMENT PRIMARY KEY,
            customer_id INT  NOT NULL,
            order_date  DATE NOT NULL,
            FOREIGN KEY (customer_id) REFERENCES customers(id)
        )
    """)


def add_orders(cursor):
    sql = "INSERT INTO orders (customer_id, order_date) VALUES (%s, %s)"
    val = [
        (1, '2026-01-05'),   # Peter
        (3, '2026-01-12'),   # Hannah
        (2, '2026-02-03'),   # Amy
        (1, '2026-02-18'),   # Peter
        (5, '2026-03-07'),   # Sandy
        (8, '2026-03-22'),   # Susan
        (10, '2026-04-09'),  # Ben
        (13, '2026-04-30'),  # Viola
    ]
    cursor.executemany(sql, val)
    return cursor.rowcount


def show_orders_with_customers(cursor):
    # INNER JOIN: match each order with its customer using customer_id = customers.id
    cursor.execute("""
        SELECT orders.id, customers.name, orders.order_date
        FROM orders
        INNER JOIN customers ON orders.customer_id = customers.id
        ORDER BY orders.id
    """)
    for order_id, customer_name, order_date in cursor.fetchall():
        print(f"Order {order_id}: {customer_name} on {order_date}")


def main():
    conn = get_connection("test_db")
    cursor = conn.cursor()

    create_customers_table(cursor)
    create_orders_table(cursor)

    # Only add data when a table is empty, so running again won't duplicate it
    cursor.execute("SELECT COUNT(*) FROM customers")
    if cursor.fetchone()[0] == 0:
        count = add_customers(cursor)
        conn.commit()
        print(f"{count} customers were inserted.\n")

    cursor.execute("SELECT COUNT(*) FROM orders")
    if cursor.fetchone()[0] == 0:
        count = add_orders(cursor)
        conn.commit()
        print(f"{count} orders were inserted.\n")

    print("Customers:")
    show_customers(cursor)

    print("\nOrders with customer names (JOIN):")
    show_orders_with_customers(cursor)

    cursor.close()
    conn.close()


if __name__ == "__main__":
    main()
