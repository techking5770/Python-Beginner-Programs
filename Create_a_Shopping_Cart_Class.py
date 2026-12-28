class ShoppingCart:

    def __init__(self, customer_name):
        self.customer_name = customer_name
        self.items = []

    def add_item(self, item_name, price):
        self.items.append([item_name, price])
        print(item_name, "added to cart!")

    def remove_item(self, item_name):
        for item in self.items:
            if item[0].lower() == item_name.lower():
                self.items.remove(item)
                print(item_name, "removed from cart!")
                return

        print("Item not found!")

    def display_cart(self):
        print("\nCustomer Name:", self.customer_name)
        print("Shopping Cart Items:")

        if len(self.items) == 0:
            print("Cart is Empty!")
        else:
            for item in self.items:
                print("Item:", item[0], "| Price:", item[1])

    def calculate_total(self):
        total = 0

        for item in self.items:
            total = total + item[1]

        print("Total Amount:", total)


cart1 = ShoppingCart("Amit")
cart2 = ShoppingCart("Priya")


cart1.add_item("Laptop", 50000)
cart1.add_item("Mouse", 500)
cart1.add_item("Keyboard", 1000)

cart1.display_cart()
cart1.calculate_total()

cart1.remove_item("Mouse")

cart1.display_cart()
cart1.calculate_total()


print("\nSecond Customer Cart:")

cart2.add_item("Headphones", 2000)
cart2.display_cart()
cart2.calculate_total()
