
class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def show_info(self):
        print("Name:    ", self.name)
        print("Price:   ", self.price)
        print("Stock:   ", self.stock)

    def sell(self, quantity):
        quantity = int(quantity)

        if quantity <= self.stock:
            if quantity > 0:
                self.stock -= quantity
                print(f"{quantity} units of {self.name} sold!")
            else:
                print("Sale quantity cannot be zero or negative.")
        else:
            print("Sale quantity exceeds available stock.")

    def restock(self, added_quantity):
        added_quantity = int(added_quantity)

        if added_quantity > 0:
            self.stock += added_quantity
            print(f"{added_quantity} units of {self.name} added.")
        else:
            print("Added quantity cannot be zero or negative.")

    def change_price(self, new_price):
        new_price = int(new_price)

        if new_price > 0:
            self.price = new_price
            print(f"Price of {self.name} changed to {new_price}.")
        else:
            print("Price cannot be zero or negative.")


products = []


while True:
    print("========== STORE MANAGEMENT ==========")
    print("1. Add Product")
    print("2. Show Products")
    print("3. Search Product")
    print("4. Sell Product")
    print("5. Restock Product")
    print("6. Change Product Price")
    print("7. Exit")
    print("8. Calculate Total Inventory Value")

    choice = input("Choose an option: ")

    if choice == "7":
        break

    elif choice == "1":
        name = input("Product name: ")
        price = int(input("Product price: "))
        stock = int(input("Product stock: "))

        products.append(Product(name, price, stock))

    elif choice == "2":
        for item in products:
            item.show_info()
            print("++++++++++++++++++++++++++++++++++++++++++++++++++++")

    elif choice == "3":
        search_name = input("Enter product name: ")
        found = False

        for item in products:
            if item.name == search_name:
                item.show_info()
                found = True

        if found == False:
            print("Product not found!")

    elif choice == "4":
        sell_name = input("Enter product name: ")
        quantity = int(input("Enter quantity: "))
        found = False

        for item in products:
            if item.name == sell_name:
                item.sell(quantity)
                found = True

        if found == False:
            print("Product not found!")

    elif choice == "5":
        restock_name = input("Enter product name: ")
        added_quantity = int(input("Enter quantity: "))
        found = False

        for item in products:
            if item.name == restock_name:
                item.restock(added_quantity)
                found = True

        if found == False:
            print("Product not found!")

    elif choice == "6":
        price_name = input("Enter product name: ")
        new_price = int(input("Enter new price: "))
        found = False

        for item in products:
            if item.name == price_name:
                item.change_price(new_price)
                found = True

        if found == False:
            print("Product not found!")

    elif choice == "8":
        total = 0

        for item in products:
            total += item.price * item.stock

        print("Total Inventory Value:", total)
