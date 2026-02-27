# -------------------- Question 1 --------------------
class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
        self.speed = 0
    
    def accelerate(self, amount):
        self.speed += amount
    
    def brake(self, amount):
        self.speed = max(0, self.speed - amount)
    
    def display_info(self):
        print(f"Car: {self.brand}, {self.model}, {self.year}")
        print(f"Current Speed: {self.speed} km/h.")

car1 = Car("BMW", "100 Series", 1994)
car2 = Car("Auti", "150", 2013)

car1.accelerate(50)
car1.brake(20)
car1.display_info()

car2.accelerate(30)
car2.brake(40)
car2.display_info()


# -------------------- Question 2 --------------------
class BankAccount:
    def __init__(self, account_holder, account_number):
        self.account_holder = account_holder
        self.account_number = account_number
        self.balance = 0
        self.transactions = []

    def deposit(self, amount):
        self.balance += amount
        self.transactions.append(f"Deposited: ${amount} tk.")

    def withdraw(self, amount):
        print(f"{self.account_holder} :")
        if amount > self.balance:
            print(f"Error: Insufficient balance !")
        else:
            self.balance -= amount
            self.transactions.append(f"Withdrew: ${amount}")

    def get_balance(self):
        print(f"Balance: ${self.balance}")

    def transaction_history(self):
        if not self.transactions:
            print("No transactions yet")
        for transaction in self.transactions:
            print(f"  - {transaction}")

acc1 = BankAccount("Mst Maria Sultana", "100000001")
acc2 = BankAccount("Gulshan Ara", "100000002")

acc1.deposit(1000)
acc1.withdraw(600)
acc1.withdraw(600)
acc1.get_balance()
acc1.transaction_history()

acc2.deposit(2000)
acc2.withdraw(1500)
acc2.transaction_history()



# -------------------- Question 3 --------------------
class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_available = True

class Library:
    def __init__(self, name):
        self.name = name
        self.books = []

    def add_book(self, book):
        self.books.append(book)
    
    def borrow_book(self, isbn):
        for book in self.books:
            if book.isbn == isbn and book.is_available:
                book.is_available = False
                return
        print("Not Available.")
    
    def return_book(self, isbn):
        for book in self.books:
            if book.isbn == isbn and not book.is_available:
                book.is_available = True
                return
        print("Not Found !!!")
    
    def show_available_books(self):
        print(f"All books :")
        available_books = [book for book in self.books if book.is_available]
        if not available_books:
            print("No Books Available")
        for book in available_books:
            print(f"{book.title}, {book.author}, {book.isbn}")


lib = Library("SEU Library")

book1 = Book("Arshinagor", "Sadat Hossain", "978-0052345009")
book2 = Book("Sankhochur", "Sadat Hossain", "978-1847933331")
book3 = Book("Sankhochur 2", "Sadat Hossain", "984-3333333")
book4 = Book("Agundana Meye", "Sadat Hossain", "984-812344")

lib.add_book(book1)
lib.add_book(book2)
lib.add_book(book3)
lib.add_book(book4)
lib.borrow_book("978-0052345009") 
lib.borrow_book("978-1847933331")  
lib.borrow_book("984-3333333")  
lib.return_book("978-1847933331")  
lib.return_book("984-3333333")  
lib.return_book("984-3333333")
lib.show_available_books()


# -------------------- Question 4 --------------------
class Employee:
    total_employees = 0
    
    def __init__(self, name, employee_id, department, salary):
        self.name = name
        self.employee_id = employee_id
        self.department = department
        self.salary = salary
        Employee.total_employees += 1
    
    def give_raise(self, percent):
        self.salary += self.salary * (percent / 100)
        print(f"{percent}% raise to {self.name}.")
    
    def details(self):
        print(f"Name: {self.name}, ID: {self.employee_id}, Department: {self.department}, Salary: ${self.salary:.2f}")

emp1 = Employee("Maria Sultana", "ID01", "HR", 10_000)
emp2 = Employee("Samia Sultana", "ID02", "Sales", 20_000)
emp3 = Employee("Ayesha Sultana", "ID03", "IT", 30_000)

emp1.give_raise(10)
emp3.give_raise(15)

emp1.details()
emp2.details()
emp3.details()

print(f"Total Employees : {Employee.total_employees}")




# -------------------- Question 5 --------------------
class ShoppingCart:
    def __init__(self, customer_name):
        self.customer_name = customer_name
        self.items = []
    
    def add_item(self, name, price, quantity):
        item = {
            "name": name, 
            "price": price, 
            "quantity": quantity
        }
        self.items.append(item)
    
    def remove_item(self, name):
        for item in self.items[:]:
            if item["name"] == name:
                self.items.remove(item)
                return
        print(f"Not found.")
    
    def total_price(self):
        total = sum(item["price"] * item['quantity'] for item in self.items)
        return total
    
    def show_cart(self):
        print(f"{self.customer_name}'s Shopping Cart:")
        if not self.items:
            print("Cart is empty")
        else:
            for item in self.items:
                item_total = item["price"] * item["quantity"]
                print(f"  - {item["name"]}: ${item["price"]} x {item["quantity"]} = ${item_total:.2f}")
            print(f"  Total: ${self.total_price():.2f}")


cart1 = ShoppingCart("Maria")
cart2 = ShoppingCart("Samia")

cart1.add_item("Braceleet", 10000, 2)
cart1.add_item("Ring", 12000, 4)
cart1.add_item("Necklace", 80000, 1)
cart2.add_item("Note Book", 400, 3)
cart2.add_item("Pencil", 10, 5)
cart2.add_item("Pen", 15, 10)
cart1.remove_item("Ring")
cart2.remove_item("Note Book")
cart1.show_cart()
cart2.show_cart()