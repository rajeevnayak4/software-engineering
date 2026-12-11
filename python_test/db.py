import os

import mysql.connector
from dotenv import load_dotenv

# Read the MySQL login details from the .env file
load_dotenv()


def get_connection(database):
    """Connect to MySQL and use the given database (it is created if it doesn't exist)."""
    conn = mysql.connector.connect(
        host=os.getenv("MYSQL_HOST"),
        port=int(os.getenv("MYSQL_PORT")),
        user=os.getenv("MYSQL_USER"),
        password=os.getenv("MYSQL_PASSWORD"),
    )
    cursor = conn.cursor()
    cursor.execute(f"CREATE DATABASE IF NOT EXISTS {database}")
    cursor.close()

    conn.database = database
    return conn
