

class book:
    def __init__(self, author,title,year):
        self.author = author
        self.title = title
        self.year = year

    def author_name(self):
        print(f"author nam of book is {self.author} ")

    def title_name(self):
        print(f"title of book is {self.title} ")

    def book_main(self):
        print(f" the book is {self.title} written by {self.author} ")

Book= book(" j.f.k rowling", "harry potter", "1990")

Book.book_main()

class Student:
    def __init__(self,name,grade):

        self.name = name
        self.grade = grade


    def name(self):
        print(f"name of student is {self.name}")

    def grade(self):
        print(f"grade of student is {self.grade}")

    def student_main(self):
        print(f"{self.name} : {self.grade} ")



student1 = Student("salman",70)
student2 = Student("adam",80)
student2.student_main()
student1.student_main()

class Book:
    def __init__(self,author,title,):
        self.author = author
        self.title = title

    def describe(self):
        print(f"{self.title} by {self.author}")

book = Book(" j.f.k rowling", "harry potter")
book.describe()


class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    def add_points(self, number):
        self.grade += number

    def show_name(self):
        print(f"Name of student is {self.name}")

    def show_grade(self):
        print(f"Grade of student is {self.grade}")

    def student_main(self):
        print(f"{self.name} : {self.grade}")

    def excellent(self):
        if self.grade >= 90:
            print(f"Excellent {self.name}")
        elif self.grade >= 80:
            print(f"Good {self.name}")
        elif self.grade >= 70:
            print(f"Below average {self.name}")
        else:
            print(f"Bad {self.name}")

# Create student objects
student1 = Student("Salman", 50)
student2 = Student("Adam", 90)

# Add points
student1.add_points(5)
student2.add_points(10)

# Test methods
student2.student_main()
student1.excellent()
student2.excellent()
student1.show_grade()
student2.show_grade()


class Counter:
    def __init__(self):
        self.value= 0

    def increment(self):
        self.value += 1

    def reset_count(self):
        self.value = 0

counter = Counter()
print(counter.value)
counter.increment()
counter.increment()
counter.increment()
counter.increment()
counter.increment()
counter.increment()
print(counter.value)
counter.reset_count()

#class book:
 #   def __init__(self, author,title,year):
  #      if title == "":
   #         raise ValueError("Title cannot be an empty string")
#
 #       self.author = author
  #      self.title = title
   #     self.year = year
#
 #   def author_name(self):
  #      print(f"author nam of book is {self.author} ")
#
 #   def title_name(self):
  #      print(f"title of book is {self.title} ")

   # def book_main(self):
    #    print(f" the book is {self.title} written by {self.author} ")

#Book= book(" j.f.k rowling", "", "1990")

#Book.book_main()

class Student:
    def __init__(self, name, grade):
        if grade < 0 or grade > 100:
            raise ValueError("Grade must be between 0 and 100")
        self.name = name
        self.grade = grade

    def add_points(self, number):
        if self.grade + number > 100:
            raise ValueError("Resulting grade cannot exceed 100")
        self.grade += number


class BankAccount:
    def __init__(self, owner, balance):
        if balance <= 0:
            raise ValueError("Balance cannot be negative")
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if self.balance - amount <= 0:
            raise ValueError("Insufficient balance")
        self.balance -= amount

    def show_balance(self):
        print(f"{self.owner}'s balance is {self.balance}")

# -------------------------------
# Using the class safely with try/except
# -------------------------------

account = BankAccount("Salman", 100)

# Deposit money safely


account.deposit(50)
account.show_balance()      # 150

account.withdraw(30)
account.show_balance()      # 120

account.show_balance()     # ❌ ValueError






class Book:
    def __init__(self, title, author):
        if title == "":
            raise ValueError("Title cannot be an empty string")
        if author == "":
            raise ValueError("Author cannot be an empty string")
        self.title = title
        self.author = author

    def show_book(self):
        print(f"{self.title} by {self.author}")


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print(f"added book {book.title}")

    def remove_book(self, book):
        if book not in self.books:
            raise ValueError("Book not found in library")
        self.books.remove(book)
        print(f"removed book {book.title}")

    def show_books(self):
        if not self.books:
            print("library is empty")
        else:
            for book in self.books:
                book.show_book()


book1 = Book("Harry Potter", "J.K. Rowling")
book2 = Book("The Hobbit", "J.R.R. Tolkien")

lib = Library()
lib.add_book(book1)
lib.add_book(book2)
lib.show_books()
lib.remove_book(book1)






print("After removing one book:")
lib.show_books()


class Student1:
    def __init__(self, name, age):
        if name == "":
            raise ValueError("Name cannot be empty")
        if age < 0 or age > 18:
            raise ValueError("Age must be between 0 and 18")
        self.name = name
        self.age = age

    def show_student(self):
        print(f"{self.name} : {self.age}")


class Classroom:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)
        print(f"added student {student.name}")

    def remove_student(self, student):
        if student not in self.students:
            raise ValueError("Student not in classroom")
        self.students.remove(student)
        print(f"removed student {student.name}")

    def show_students(self):
        if not self.students:
            print("classroom is empty")
        else:
            for student in self.students:
                student.show_student()


# -------------------------------
# Create Student1 objects
# -------------------------------
student1 = Student1("Salman", 14)
student2 = Student1("Adam", 18)

# -------------------------------
# Create Classroom and test
# -------------------------------
classroom = Classroom()
classroom.add_student(student1)
classroom.add_student(student2)

print("All students in classroom:")
classroom.show_students()

classroom.remove_student(student1)
print("After removing one student:")
classroom.show_students()

"""
Mini Project:
Customer Order Tracker with Inventory

Features:
- Add products to inventory
- Add customers
- Customer can place an order
- Inventory updates after order
- Show customer orders
"""


# ---------- Classes ----------

class Customer:
    def __init__(self, name):
        self.name = name
        self.orders = []

    def add_order(self, product_name, quantity, total_price):
        self.orders.append({
            "product": product_name,
            "quantity": quantity,
            "total_price": total_price
        })


# ---------- Inventory ----------

inventory = {
    "Apple": {"price": 1.5, "quantity": 10},
    "Banana": {"price": 1.0, "quantity": 20},
    "Orange": {"price": 2.0, "quantity": 5}
}


# ---------- Function: Place Order ----------

def place_order(customer, product_name, quantity):
    # Check if product exists
    if product_name not in inventory:
        print("❌ Product not found.")
        return

    product = inventory[product_name]

    # Check stock availability
    if quantity > product["quantity"]:
        print("❌ Not enough stock available.")
        return

    # Calculate total price
    total_price = product["price"] * quantity

    # Update inventory
    product["quantity"] -= quantity

    # Save order to customer
    customer.add_order(product_name, quantity, total_price)

    print(f"✅ {customer.name} ordered {quantity} {product_name}(s).")
    print(f"💰 Total price: ${total_price}")
    print(f"📦 Remaining stock: {product['quantity']}")


# ---------- Test the Code ----------

# Create customer
customer1 = Customer("Alice")

# Place orders
place_order(customer1, "Apple", 3)
place_order(customer1, "Orange", 2)
place_order(customer1, "Banana", 30)   # Not enough stock

# Show customer orders
print("\n🧾 Customer Orders:")
for order in customer1.orders:
    print(order)

print(customer1.name)

class bank:
    def __init__(self, owner,balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount  <=0:
            raise ValueError("Deposit amount must be positive")
        else:
            self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive. dont waste our time")
        if amount > self.balance:
            raise ValueError("Insufficient balance")

        self.balance -= amount

    def show_balance(self):
        print(f"{self.owner}'s balance is {self.balance}")

bank1 = bank("Alice", 100)
deposit = bank1.deposit(50)
withdraw = bank1.withdraw(200)
bank1.show_balance()












