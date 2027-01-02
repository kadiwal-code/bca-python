from lab_db import open_db, show_all
try:
    db = open_db()
    cursor = db.cursor()
    show_all(cursor)
    cursor.close()
    db.close()
except Exception as error:
    print("MySQL error:", error)
