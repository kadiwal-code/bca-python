from mysql.connector import Error
from lab_db import open_db, show_all

try:
    with open_db() as db, db.cursor() as cursor:
        show_all(cursor)
except Error as error:
    print(f"MySQL error: {error}")
