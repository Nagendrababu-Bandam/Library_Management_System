"""Main features and business rules."""
from datetime import date
from models import Book, Student, Transaction
from storage import load_data, save_data
from validators import valid_email, valid_mobile
from validators import non_negative, non_negative_int

class Library:
    def __init__(self):
        self.books = load_data("books.json")
        self.students = load_data("students.json")
        self.transactions = load_data("transactions.json")

    def save_all(self):
        save_data("books.json", self.books)
        save_data("students.json", self.students)
        save_data("transactions.json", self.transactions)

    def ask(self, prompt):
        value = input(prompt).strip()
        if not value:
            raise ValueError("Input cannot be empty.")
        return value

    def find_book(self, book_id):
        return next((b for b in self.books if b["book_id"] == book_id), None)

    def add_book(self):
        book_id = self.ask("Book ID: ")
        if self.find_book(book_id):
            raise ValueError("Book ID already exists.")
        name = self.ask("Book name: ")
        author = self.ask("Author: ")
        category = self.ask("Category: ")
        price = non_negative(input("Price: "), "Price")
        quantity = non_negative_int(input("Quantity: "), "Quantity")
        self.books.append(Book(book_id, name, author, category,
                               price, quantity).to_dict())
        self.save_all()
        print("Book added.")

    def view_books(self):
        for book in self.books:
            print(book)
        if not self.books:
            print("No books found.")

    def search_book(self):
        key = self.ask("Book ID or name: ").lower()
        found = [b for b in self.books
                 if key in b["book_id"].lower()
                 or key in b["name"].lower()]
        for book in found:
            print(book)
        if not found:
            print("No matching book.")

    def update_book(self):
        book = self.find_book(self.ask("Book ID: "))
        if not book:
            raise ValueError("Book not found.")
        book["name"] = self.ask("New name: ")
        book["author"] = self.ask("New author: ")
        self.save_all()
        print("Book updated.")

    def remove_book(self):
        book = self.find_book(self.ask("Book ID: "))
        if not book:
            raise ValueError("Book not found.")
        if book["available"] != book["quantity"]:
            raise ValueError("Return all copies before removing.")
        self.books.remove(book)
        self.save_all()
        print("Book removed.")

    def register_student(self):
        sid = self.ask("Student ID: ")
        if any(s["student_id"] == sid for s in self.students):
            raise ValueError("Student ID already exists.")
        name = self.ask("Student name: ")
        email = self.ask("Email: ")
        mobile = self.ask("10-digit mobile: ")
        course = self.ask("Course: ")
        if not valid_email(email):
            raise ValueError("Invalid email.")
        if not valid_mobile(mobile):
            raise ValueError("Invalid mobile number.")
        self.students.append(Student(sid, name, email, mobile,
                                      course).to_dict())
        self.save_all()
        print("Student registered.")

    def view_students(self):
        for student in self.students:
            print(student)
        if not self.students:
            print("No students found.")

    def borrow_book(self):
        sid = self.ask("Student ID: ")
        bid = self.ask("Book ID: ")
        if not any(s["student_id"] == sid for s in self.students):
            raise ValueError("Student not found.")
        book = self.find_book(bid)
        if not book:
            raise ValueError("Book not found.")
        if book["available"] <= 0:
            raise ValueError("No copies available.")
        active = any(t["student_id"] == sid and t["book_id"] == bid
                     and t["status"] == "Borrowed"
                     for t in self.transactions)
        if active:
            raise ValueError("Return this book before borrowing again.")
        tid = str(max([int(t["transaction_id"])
                       for t in self.transactions] + [0]) + 1)
        record = Transaction(tid, sid, bid, date.today().isoformat())
        self.transactions.append(record.to_dict())
        book["available"] -= 1
        self.save_all()
        print("Book borrowed. Transaction ID:", tid)

    def return_book(self):
        tid = self.ask("Transaction ID: ")
        record = next((t for t in self.transactions
                       if t["transaction_id"] == tid), None)
        if not record:
            raise ValueError("Transaction not found.")
        if record["status"] == "Returned":
            raise ValueError("Already returned.")
        record["status"] = "Returned"
        record["return_date"] = date.today().isoformat()
        book = self.find_book(record["book_id"])
        if book:
            book["available"] += 1
        self.save_all()
        print("Book returned.")

    def view_transactions(self):
        for item in self.transactions:
            print(item)
        if not self.transactions:
            print("No borrowing history.")

    def show_reports(self):
        total = sum(b["quantity"] for b in self.books)
        available = sum(b["available"] for b in self.books)
        active_students = {t["student_id"] for t in self.transactions
                           if t["status"] == "Borrowed"}
        print("\n===== LIBRARY REPORT =====")
        print("Book titles:", len(self.books))
        print("Total copies:", total)
        print("Available copies:", available)
        print("Borrowed copies:", total - available)
        print("Registered students:", len(self.students))
        print("Students with books:", len(active_students))
