"""Data classes for the project."""
class Book:
    def __init__(self, book_id, name, author, category, price, quantity):
        self.book_id = book_id
        self.name = name
        self.author = author
        self.category = category
        self.price = price
        self.quantity = quantity
        self.available = quantity

    def to_dict(self):
        return self.__dict__.copy()

class Student:
    def __init__(self, student_id, name, email, mobile, course):
        self.student_id = student_id
        self.name = name
        self.email = email
        self.mobile = mobile
        self.course = course

    def to_dict(self):
        return self.__dict__.copy()

class Transaction:
    def __init__(self, transaction_id, student_id, book_id, borrow_date):
        self.transaction_id = transaction_id
        self.student_id = student_id
        self.book_id = book_id
        self.borrow_date = borrow_date
        self.return_date = ""
        self.status = "Borrowed"

    def to_dict(self):
        return self.__dict__.copy()
