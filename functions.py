#1 warm up
import orders


def calculate_total_price(price,quantity):
    total_price = price * quantity
    return total_price

calculate= calculate_total_price(100,4)
print(f" the price is {calculate}")

#2. warm up
def is_valid_price(price):
    if price < 0:
        print("Invalid price")
    else:
        return price
is_valid= is_valid_price(-10)
print(f" the price is {is_valid}")


# 3.code reusibility and organization
def add_student(students, student_name, subject, grade):
    student={
        "student_name": student_name,
        "subject": subject,
        "grade": grade
    }
    students.append(student)

def print_student(students):
    for student in students:
        print(f"{student['student_name']} in {student['subject']} has a grade of {student['grade']}")

def get_students_above_grade(students, min_grade):
    result=[]
    for student in students:
        if student['grade'] >= min_grade:
            result.append(student)
    return result

def main():
    students=[]
    add_student(students,"salman","math",40)
    add_student(students,"Adam","math",70)
    add_student(students,"James","math",80)

    print("all students")
    print_student(students)

    passed= get_students_above_grade(students,50)
    print("\n students above grade 50:")
    print_student(passed)

main()

import json

file_name= "orders.json"

def load_orders(file_name):
    with open (file_name,"r") as file:
        return json.load(file)

def save_orders(file_name,orders):
    with open (file_name,"w") as file:
        json.dump(orders, file,indent=2)

def add_order(orders, customer_name, product, price):
    order = {
        "customer": customer_name,
        "product": product,
        "price": price
    }

    orders.append(order)
    save_orders(file_name,orders)

def print_orders(orders,currency="$"):
    for order in orders:
        print(f"{order['customer']} bought {order['product']} for {currency}{order['price']}")

def add_order_with_validation(orders, customer_name, product, price):
    if not is_valid_price(price):
        return False
    add_order(orders, customer_name, product, price)
    return True



def get_products_under_price(orders, max_price):
    cheap_products = []
    for order in orders:
        if order["price"] <= max_price:
            cheap_products.append(order)
    return cheap_products





def main():
    orders = load_orders("orders.json")


    # Add some orders


expenses = [
    {"name": "Ads", "category": "Marketing", "amount": 300},
    {"name": "Hosting", "category": "Tech", "amount": 50},
    {"name": "Domain", "category": "Tech", "amount": 15},
]
def filter_expenses(expenses, category=None, min_amount=0):
    filtered_expenses = []
    for expense in expenses:
        category_match = (category is None or expense["category"]==category)

        amount_match = expense["amount"] >= min_amount

        if category_match and amount_match:
            filtered_expenses.append(expense)

    return filtered_expenses

result = filter_expenses(expenses, category="Tech", min_amount=20)
print(result)


















