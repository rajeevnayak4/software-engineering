def create_student_table(conn):
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS student (
            id      INT AUTO_INCREMENT PRIMARY KEY,
            name    VARCHAR(100) NOT NULL,
            address VARCHAR(255) NOT NULL,
            age     INT          NOT NULL
        )
    """)
    cursor.close()


def add_student(conn, name, address, age):
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO student (name, address, age) VALUES (%s, %s, %s)",
        (name, address, age),
    )
    conn.commit()
    new_id = cursor.lastrowid
    cursor.close()
    return new_id


def update_student(conn, student_id, name, address, age):
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE student SET name = %s, address = %s, age = %s WHERE id = %s",
        (name, address, age, student_id),
    )
    conn.commit()
    found = cursor.rowcount > 0
    cursor.close()
    return found


def delete_student(conn, student_id):
    cursor = conn.cursor()
    cursor.execute("DELETE FROM student WHERE id = %s", (student_id,))
    conn.commit()
    found = cursor.rowcount > 0
    cursor.close()
    return found


def get_all_students(conn):
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, address, age FROM student")
    students = cursor.fetchall()
    cursor.close()
    return students
