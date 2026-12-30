from mysql.connector import Error
from lab_db import open_db

try:
    roll_no = int(input("Search roll no.: "))
    with open_db() as db, db.cursor() as cursor:
        cursor.execute(
            "SELECT roll_no, name, marks "
            "FROM students WHERE roll_no = %s",
            (roll_no,),
        )
        row = cursor.fetchone()
        if row is None:
            print("Record not found.")
        else:
            roll, name, marks = row
            print(f"{roll} | {name} | {marks}")
except ValueError:
    print("Enter a valid roll number.")
except Error as error:
    print(f"MySQL error: {error}")
