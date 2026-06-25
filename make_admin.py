import sqlite3

conn = sqlite3.connect("ecommerce.db")
cursor = conn.cursor()

cursor.execute(
    "UPDATE users SET role = 'admin' WHERE email = ?",
    ("sai@gmail.com",)
)

conn.commit()

print("User promoted to admin!")

conn.close()