import requests
import sqlite3

API_URL = "https://openlibrary.org/search.json?q=python&limit=5"
DB_NAME="books.db"


def fetch_books():
    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.RequestException as e:
        print("Failed to fetch books from API:", e)
        exit()

    return data["docs"]



def create_table(cur):
    cur.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id       INTEGER PRIMARY KEY AUTOINCREMENT,
            title     TEXT NOT NULL,
            author TEXT,
            publication_year   INTEGER,
            unique(title, author, publication_year)
        )
    """)

def insert_books(cur,books):
    for book in books:
        title = book.get("title")
        authors = ", ".join(book.get("author_name", ["Unknown"]))
        year = book.get("first_publish_year")

        cur.execute(
            "INSERT OR IGNORE INTO books (title, author, publication_year) VALUES (?, ?, ?)",
            (title, authors, year)
        )


def display_books(cur):
    print("\nBooks stored in the database:\n")

    cur.execute("SELECT id, title, author, publication_year FROM books")
    rows = cur.fetchall()

    for row in rows:
        print(row[0], "|", row[1], "|", row[2], "|", row[3])



def main():
    books = fetch_books()
    conn=sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    create_table(cur)
    insert_books(cur,books)
    conn.commit()
    display_books(cur)
    conn.close()

if __name__ == "__main__":
    main()

