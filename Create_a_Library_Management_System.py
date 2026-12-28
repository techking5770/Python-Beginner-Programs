class Library:

    def __init__(self):
        self.books = []

    def add_book(self, book_name):
        self.books.append(book_name)
        print("Book Added Successfully!")

    def display_books(self):
        print("\nAvailable Books:")

        if len(self.books) == 0:
            print("No Books Available!")
        else:
            for book in self.books:
                print(book)

    def borrow_book(self, book_name):
        if book_name in self.books:
            self.books.remove(book_name)
            print("Book Borrowed Successfully!")
        else:
            print("Book Not Available!")

    def return_book(self, book_name):
        self.books.append(book_name)
        print("Book Returned Successfully!")


# Creating Object

library = Library()


# Main Menu

while True:

    print("\n====== LIBRARY MANAGEMENT SYSTEM ======")
    print("1. Add Book")
    print("2. Display Books")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        book_name = input("Enter Book Name: ")
        library.add_book(book_name)

    elif choice == "2":
        library.display_books()

    elif choice == "3":
        book_name = input("Enter Book Name to Borrow: ")
        library.borrow_book(book_name)

    elif choice == "4":
        book_name = input("Enter Book Name to Return: ")
        library.return_book(book_name)

    elif choice == "5":
        print("Thank You for Using Library Management System!")
        break

    else:
        print("Invalid Choice! Please Try Again.")
