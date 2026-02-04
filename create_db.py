import sqlite3
import pandas as pd

# Create a dummy database
conn = sqlite3.connect('dummy.db')
cursor = conn.cursor()

# Create a users table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        email TEXT NOT NULL,
        signup_date TEXT
    )
''')

# Insert some sample data
users = [
    (1, 'Alice Smith', 'alice@example.com', '2023-01-01'),
    (2, 'Bob Jones', 'bob@example.com', '2023-01-15'),
    (3, 'Charlie Brown', 'charlie@example.com', '2023-02-01')
]

cursor.executemany('INSERT OR IGNORE INTO users VALUES (?, ?, ?, ?)', users)

conn.commit()

# Verify data
df = pd.read_sql_query("SELECT * FROM users", conn)
print("Database created with sample data:")
print(df)

conn.close()
