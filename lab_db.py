from getpass import getpass
from mysql.connector import connect
def open_db():
    user = input("MySQL user [root]: ")
    if user == "":
        user = "root"
    password = getpass("MySQL password: ")
    db = connect(host="localhost", user=user, password=password, database="bca_lab")
    return db
def show_all(cursor):
    cursor.execute("SELECT roll, name, marks FROM students ORDER BY roll")
    rows = cursor.fetchall()
    if len(rows) == 0:
        print("No records.")
    else:
        print("Roll | Name | Marks")
        for row in rows:
            print(row[0], "|", row[1], "|", row[2])
