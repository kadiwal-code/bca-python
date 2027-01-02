from lab_db import open_db
try:
    db = open_db()
    cursor = db.cursor()
    roll = int(input("Enter the roll number: "))
    cursor.execute("SELECT roll, name, marks FROM students WHERE roll = %s", (roll,))
    row = cursor.fetchone()
    if row is None:
        print("Record not found.")
    else:
        print("Roll:", row[0])
        print("Name:", row[1])
        print("Marks:", row[2])
    cursor.close()
    db.close()
except Exception as error:
    print("MySQL error:", error)
