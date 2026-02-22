# Exercise: Most Valuable Customer
from os import remove
from os.path import split

# Step 1: Define customer spending
Customer_spending = {
    "salman": 1000,
    "mariam": 400,
    "belall": 2000,
    "adam": 900
}

# Step 2: Initialize variables to track top customer
top_customer = None
top_amount = 0

# Step 3: Loop through each customer and spending
for customer, amount in Customer_spending.items():
    if amount > top_amount:
        top_amount = amount
        top_customer = customer

# Step 4: Print the result
print(f"{top_customer} spent the most: {top_amount}")


scores ={
    "Alice": 88,
    "Bob": 95,
    "Charlie": 92,
    "Diana": 95
}

top_costumer1 = None
top_amount1= 0
for costumer , amount in scores.items():
    if amount >= top_amount1:
        top_amount1 = amount
        top_costumer1 = costumer
print(f"{top_costumer1} spent the most: {top_amount1}")


sales = {
    "Laptop": 50,
    "Phone": 75,
    "Tablet": 40,
    "Headphones": 75
}
top_costumer2 = None
top_amount2= 0
for costumer,amount in sales.items():
    if amount > top_amount2:
        top_amount2 = amount
        top_costumer2 = costumer

print(f"{top_costumer2} spent the most: {top_amount2}")


books = {
    "1984": 328,
    "War and Peace": 1225,
    "The Hobbit": 310,
    "Dune": 412
}
longest_book = None
book_page=0
for book, page in books.items():
    if page > book_page:
        book_page = page
        longest_book = book

print(f"{longest_book} has: {book_page}")

scores = {"Alice": 88, "Bob": 95, "Charlie": 92, "Diana": 95}

top_student = max(scores, key=scores.get)
top_score = scores[top_student]

print(f"{top_student} scored the highest: {top_score}")


'''products = {"Apple": 97, "Banana": 98, "Cherry": 100}
max_price = float(input("enter your maximum price"))
for product,price in products.items():
    if price <= max_price:
        print("-" ,product)'''

Stock={
    "butter": 0,
    "fish": 10,
    "chicken": 5,
    "coockies":0,
    "chips":1

}
unavailable= None
new_stock=0
for item,stock in Stock.items():
    if stock == new_stock:
        print(f"{item} is out of stock")
    else:
        print(f"{item} is in stock but you can buy max {stock}")

# 3Create a list of prices. For each price, if it’s over $20, apply a 10% discount and print the new price. Otherwise, print the original price.

prices = [15, 25, 30, 10]
for price in prices:
    if price >=20:
        price -= price /10
        print(f"the price after 10% discount for {price} : ")
    else:
        price=price
        print(f"you dont have the discount because you bought less than $20 so the price is {price} ")

# 4.Ask the user to input their favorite items (loop until they type “done”). Then check a given list of items and print which of the favorites are available.

while True:
    favorite_item = input("Enter your favorite item (type 'done' to finish): ")

    if favorite_item == 'done':
        break

    print(favorite_item)

print("finished")

#5.You have a fixed budget. Keep asking the user to enter expenses until:



budget = float(input("Enter your budget: "))
total_spent = 0

while True:
    expense = input("Enter expense (or type 'stop'): ")

    if expense.lower() == "stop":
        break

    expense = float(expense)
    total_spent += expense
    budget -= expense

    if budget <= 0:
        break

print("\nSummary:")
print("Total spent:", total_spent)

if budget < 0:
    print("Overspent by:", abs(budget))
else:
    print("Remaining budget:", budget)


data_limit = float(input("Enter your data limit (GB): "))
total_used = 0

while True:
    usage = input("Enter data used (GB) or type 'stop': ")

    if usage.lower() == "stop":
        break

    usage = float(usage)
    total_used += usage
    data_limit -= usage

    if data_limit <= 0:
        break

print("\nSummary:")
print("Total data used:", total_used, "GB")

if data_limit < 0:
    print("Extra data used:", abs(data_limit), "GB")
else:
    print("Remaining data:", data_limit, "GB")














