# Library Book Management System

A Python CLI application with SQLite storage for managing library books, searching catalog entries, and tracking issued and returned books.

## Features
- Add new books with title, author, and copy count
- View all books with live available/total count
- Search books by title or author
- Issue books to borrowers (prevents issuing when out of stock)
- Return issued books and view currently issued records

## Database Schema (`library_books.db`)
- **books**: `book_id` (PK), `title`, `author`, `total_qty`, `available_qty`
- **issues**: `issue_id` (PK), `book_id` (FK), `borrower`, `issue_date`, `return_date`

## Run
```bash
python main.py
```
