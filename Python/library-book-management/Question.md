# Project 2: Library Book Management System

## Problem Statement
Develop a basic library system to add books, search for books, issue books, and return books. The system maintains a simple record of available and issued books.

## Features (SQLite + CLI)
- Persistent SQLite storage (`library_books.db`) with `books` and `issues` tables.
- Add new books with Title, Author, and Total Copies.
- Search books by Title or Author.
- Issue books to borrowers (tracks `available_qty` and active issue records).
- Return issued books and view both available catalog and currently issued books.
