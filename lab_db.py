from getpass import getpass
from mysql.connector import connect


def open_db():
    user = input("MySQL user [root]: ").strip() or "root"
    password = getpass("MySQL password: ")
    return connect(
        host="127.0.0.1",
        port=3306,
        user=user,
        password=password,
        database="bca_sem4_lab",
        connection_timeout=5,
    )


def show_all(cursor):
    cursor.execute(
        "SELECT roll_no, name, marks "
        "FROM students ORDER BY roll_no"
    )
    rows = cursor.fetchall()
    if rows:
        print("Roll | Name | Marks")
        for roll, name, marks in rows:
            print(f"{roll} | {name} | {marks}")
    else:
        print("No records.")
