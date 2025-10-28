import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",             # change if different
        password="@bdul1008", # <-- put your MySQL password here
        database="task_manager"
    )

def init_db():
    # connect without database first to create it if needed
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="@bdul1008"  # same password here
    )
    cursor = conn.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS task_manager")
    conn.database = "task_manager"
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INT AUTO_INCREMENT PRIMARY KEY,
            title VARCHAR(255),
            status BOOLEAN DEFAULT FALSE
        )
    """)
    conn.commit()
    conn.close()
