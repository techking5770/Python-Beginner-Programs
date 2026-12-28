
class Book:

    def __init__(self, title, author, price, pages):
        self.title = title
        self.author = author
        self.price = price
        self.pages = pages

    def display_details(self):
        print("Book Title:", self.title)
        print("Book Author:", self.author)
        print("Book Price:", self.price)
        print("Total Pages:", self.pages)

    def apply_discount(self, discount):
        self.price = self.price - (self.price * discount / 100)
        print("Discount Applied Successfully!")

    def read_book(self):
        print("You are reading:", self.title)



book1 = Book("Python Programming", "John Smith", 500, 350)
book2 = Book("Data Science", "Robert Brown", 700, 450)


print("Book 1 Details:")
book1.display_details()

book1.apply_discount(10)

print("\nUpdated Book Price:", book1.price)

book1.read_book()


print("\nBook 2 Details:")
book2.display_details()
