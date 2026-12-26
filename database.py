import sqlite3

def get_connection():
    connection = sqlite3.connect("articles.db")
    connection.row_factory = sqlite3.Row
    return connection

connection = get_connection()

connection.execute("""
    CREATE TABLE IF NOT EXISTS articles (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        content TEXT NOT NULL,
        author TEXT NOT NULL,
        category TEXT NOT NULL,
        createdAt TEXT NOT NULL,
        updatedAt TEXT NOT NULL
    )
""")

connection.commit()
connection.close()