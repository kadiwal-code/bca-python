from lab_db import open_db, show_all
try:
    db = open_db()
    cursor = db.cursor()
    roll = int(input("Roll number to update: "))
    marks = int(input("New marks: "))
    cursor.execute("UPDATE students SET marks = %s WHERE roll = %s", (marks, roll))
    db.commit()
    print("Rows updated:", cursor.rowcount)
    show_all(cursor)
    roll = int(input("Roll number to delete: "))
    cursor.execute("DELETE FROM students WHERE roll = %s", (roll,))
    db.commit()
    print("Rows deleted:", cursor.rowcount)
    show_all(cursor)
    cursor.close()
    db.close()
except Exception as error:
    print("MySQL error:", error)
