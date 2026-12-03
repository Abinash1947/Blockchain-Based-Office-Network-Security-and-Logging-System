import sqlite3
conn = sqlite3.connect('office.db')
cursor = conn.cursor()
cursor.execute('''
CREATE TABLE IF NOT EXISTS logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT,
    data TEXT,
    hash TEXT
)
''')
conn.commit()
print("Data created successfully")
