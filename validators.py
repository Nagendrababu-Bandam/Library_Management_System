"""Input validation helpers using regex."""
import re

def valid_email(email):
    pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
    return re.fullmatch(pattern, email) is not None

def valid_mobile(mobile):
    return re.fullmatch(r"[6-9][0-9]{9}", mobile) is not None

def non_negative(value, label):
    number = float(value)
    if number < 0:
        raise ValueError(label + " cannot be negative.")
    return number

def non_negative_int(value, label):
    number = int(value)
    if number < 0:
        raise ValueError(label + " cannot be negative.")
    return number
