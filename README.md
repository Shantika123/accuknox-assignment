# AccuKnox – AI Security Engineer Trainee Assignment

**Shantika Subhash Naik** – solutions to Problem Statement 1.

All three tasks are in Python 3 and use SQLite (built into Python) for
storage. I tried to handle them the same way throughout: parameterized SQL
queries to prevent SQL injection, checking input before trusting it, proper
error handling, and code split into small functions.

## Repository structure

| Folder | Task | Main file |
|---|---|---|
| [`task1_books`](task1_books) | 1.1 – Fetch books from a REST API, store them in SQLite, display them | `books.py` |
| [`task2_scores`](task2_scores) | 1.2 – Fetch student scores from an API, calculate the average, plot a bar chart | `scores.py` |
| [`task3_csv`](task3_csv) | 1.3 – Import users from a CSV file into SQLite | `import_users.py` |

Each folder has an `assumptions.txt` explaining the choices I made and why.

## Setup

```bash
pip install requests matplotlib
```

## Running the tasks

### Task 1.1 – Books API to SQLite
```bash
cd task1_books
python books.py
```
Pulls 5 books from the Open Library API, saves them to `books.db`, then
reads them back from the database and prints them.

### Task 1.2 – Student scores, average and bar chart
```bash
cd task2_scores
python -m http.server 8000      # Terminal 1: serves students.json as a local API
python scores.py                # Terminal 2
```
Fetches the scores from the local API, prints the class average (80.25)
and saves the chart as `scores_chart.png`.

![Student scores chart](task2_scores/scores_chart.png)

### Task 1.3 – CSV to SQLite
```bash
cd task3_csv
python import_users.py
```
Reads `users.csv`, skips invalid rows and duplicates, and stores the valid
users in `users.db`.

## Main design decisions

- **SQL injection:** every query uses `?` placeholders. Nothing is built
  with string formatting.
- **Checking input:** API data in Task 1.1 and CSV rows in Task 1.3 are
  cleaned and checked before they're stored. (Task 1.2 currently trusts its
  data; the limitations section in its assumptions file covers this.)
- **No duplicates:** `UNIQUE` constraints plus `INSERT OR IGNORE` mean the
  scripts can be run again without adding the same rows twice.
- **Errors:** API calls use timeouts and status checks, and print a clear
  message if something goes wrong.

## Tech used

Python 3, requests, sqlite3, csv, matplotlib
