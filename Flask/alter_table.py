import sqlite3

conn = sqlite3.connect('instance/todo.db')  
cursor = conn.cursor()


cursor.execute("ALTER TABLE tasks ADD COLUMN due_date TEXT;")
conn.commit()
conn.close()

print("due_date column added successfully.")
