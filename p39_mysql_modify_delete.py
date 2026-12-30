from mysql.connector import Error
from lab_db import open_db, show_all


def main():
    update_roll = int(input("Roll no. to update: "))
    marks = int(input("New marks (0-100): "))
    delete_roll = int(input("Roll no. to delete: "))

    if not 0 <= marks <= 100:
        print("Marks must be between 0 and 100.")
        return

    with open_db() as db, db.cursor() as cursor:
        cursor.execute(
            "UPDATE students SET marks = %s "
            "WHERE roll_no = %s",
            (marks, update_roll),
        )
        updated = cursor.rowcount

        cursor.execute(
            "DELETE FROM students WHERE roll_no = %s",
            (delete_roll,),
        )
        deleted = cursor.rowcount
        db.commit()

        print(f"Rows changed: {updated}")
        print(f"Rows deleted: {deleted}")
        show_all(cursor)


try:
    main()
except ValueError:
    print("Use integer inputs.")
except Error as error:
    print(f"MySQL error: {error}")
