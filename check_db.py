import sqlite3

conn = sqlite3.connect("aptitude_bot.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM questions")
rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()