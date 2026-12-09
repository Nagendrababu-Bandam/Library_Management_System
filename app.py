"""Library Management System | Developer: Bandam Nagendrababu"""
from library import Library

def show_menu():
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    options = ["Add book", "View books", "Search book", "Update book",
               "Remove book", "Register student", "View students",
               "Borrow book", "Return book", "Borrow history", "Reports"]
    for number, option in enumerate(options, start=1):
        print(f"{number}. {option}")
    print("0. Exit")

def main():
    library = Library()
    while True:
        show_menu()
        choice = input("Choose an option: ").strip()
        try:
            actions = {
                "1": library.add_book, "2": library.view_books,
                "3": library.search_book, "4": library.update_book,
                "5": library.remove_book, "6": library.register_student,
                "7": library.view_students, "8": library.borrow_book,
                "9": library.return_book, "10": library.view_transactions,
                "11": library.show_reports
            }
            if choice == "0":
                print("Thank you!"); break
            action = actions.get(choice)
            if action:
                action()
            else:
                print("Choose a number from 0 to 11.")
        except (ValueError, KeyError) as error:
            print("Error:", error)
        except Exception as error:
            print("Unexpected error:", error)

if __name__ == "__main__":
    main()
