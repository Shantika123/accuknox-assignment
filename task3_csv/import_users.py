import csv
import sqlite3

CSV_FILE="users.csv"
DB_NAME="users.db"


def is_valid_user(name,email):
    if name=="":
        return False

    if "@" not in email:
        return False

    domain=email.split("@")[1]
    if "." not in domain:
        return False

    return True

def read_users(filename):
    valid_users=[]
    with open(filename, newline="", encoding="utf-8") as file:
        reader=csv.DictReader(file)
        for row in reader:
            name=row["name"].strip()
            email=row["email"].strip().lower()

            if is_valid_user(name,email):
                valid_users.append((name,email))

            else:
                print("SKIPPED(invalid): ",name,email)

    return valid_users

def create_table(cur):
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id    INTEGER PRIMARY KEY AUTOINCREMENT,
            name  TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )
    """)

def insert_users(cur,users):
    for name,email in users:
        cur.execute(
            "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
            (name, email)
        )

        if cur.rowcount == 0:
            print("SKIPPED (duplicate): ", name, email)


def display_users(cur):
    print("\nUsers stored in the database:\n")
    cur.execute("SELECT id, name, email FROM users")
    rows=cur.fetchall()
    for row in rows:
        print(row[0], "|", row[1], "|", row[2])



def main():
    users=read_users(CSV_FILE)
    conn=sqlite3.connect(DB_NAME)
    cur=conn.cursor()
    create_table(cur)
    insert_users(cur,users)
    conn.commit()
    display_users(cur)
    conn.close()

if __name__ == "__main__":
    main()