
class Book:
    def __init__(self, title, author, price, is_available=True):
        self.title = title
        self.author = author
        self.price = price
        self.is_available = is_available

    def show_info(self):
        print("\n--- Book Information ---")
        print("Title:", self.title)
        print("Author:", self.author)
        print("Price:", self.price)
        print("Available:", self.is_available)

    def borrow(self):
        if self.is_available:
            self.is_available = False
            print("Book borrowed successfully!")
        else:
            print("This book is not available!")

    def return_book(self):
        if not self.is_available:
            self.is_available = True
            print("Book returned successfully!")
        else:
            print("This book is already available!")

    def check_status(self):
        if self.is_available:
            print("Status: Available")
        else:
            print("Status: Not Available")



book1 = Book("Python Basics", "Ali", 250000)
book2 = Book("Machine Learning", "Mohammad", 450000)
book3 = Book("Artificial Intelligence", "safdar", 600000)


book1.show_info()
book1.borrow()
book1.check_status()
book1.return_book()
book1.check_status()
