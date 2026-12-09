<<<<<<< HEAD
# Library Management System
**Developer:** Bandam Nagendrababu

A beginner-friendly, console-based Python project based on the supplied
assignment requirements. Uses Python 3 and JSON file storage. No pip packages.

## Run in VS Code
1. Open Terminal → New Terminal.
2. Run `python --version`.
3. Run `python app.py`.

## Folder layout
```text
Library_Management_System/
|-- app.py
|-- library.py
|-- models.py
|-- storage.py
|-- validators.py
|-- data/
|   |-- books.json
|   |-- students.json
|   |-- transactions.json
|-- tests/
|-- docs/
|-- README.md
```

## Explain the program
- `app.py`: displays menu, reads option, calls a Library method.
- `library.py`: implements book, student, borrowing, return, and report rules.
- `models.py`: defines Book, Student, and Transaction classes.
- `validators.py`: validates email, mobile, and non-negative numbers.
- `storage.py`: reads and writes JSON files in `data/`.

## GitHub push
Create an empty GitHub repository named `Library_Management_System`.
In this folder's VS Code terminal, run:
```bash
git init
git add .
git commit -m "Add Library Management System Python project"
git branch -M main
git remote add origin https://github.com/Nagendrababu-Bandam/Library_Management_System.git
git push -u origin main
```

## Test checklist
Test valid and duplicate book IDs, invalid student email, borrowing a book,
zero stock, returning a book, double return, unknown IDs, and data persistence
after restarting the app.

## Scope
This assignment is console-based and uses JSON files. It is not a Flask or
MySQL project. For production, add stronger authentication, tests, and a database.