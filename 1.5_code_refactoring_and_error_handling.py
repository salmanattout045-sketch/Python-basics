# what is syntax erorr: it is when python reads your code but dosent know what to do with it.
#exmp:
#print(3/1))
from json import JSONDecodeError

# 2. type of erorr is - execptions:
# so exeption dosen't have any syntax erorr but it has an erorr during an execution in the terminal its called zero division error it only happens when we divide something by 0

#print(3/0)


#now unlike the raising erorrs you can also raise exeptions meaning rather than giving erorrs it will print something that you've raise:

#raise Exception("You cant divide by zero")
#print(3 / 0)

#import sys # basically which platform the code is running on

#class WrongOsAnswer(Exception):
 #   pass
#if not sys.platform.startswith('linux'):
  #  raise Exception("wrong Os")
#print("hello world")



#Now lets have deep dive into try / except
try:
    f= open("currupt_file.txt")
    if f.name == "currupt_file.txt":
        raise Exception

except FileNotFoundError as e : #problem with Exception its to generic thats why
    print(e)
except Exception as e :
    print(" Error")
else:
    print(f.read())         # else is used mainly that if something dosent have this exception then print the code
    f.close()               # so you can use both specific and generic but make sure generic one is below either wont work

#so we use try and except when we dont want our error to be publicly seen as the same error thats the main use of it.
#so else is used if try clause of except didnt raise
finally:
    print("executing finally")

# so now "finally": finally runs no matter what happens whether the code is successful or whether we throw an exception
# so this is useful for making sure you release certain resourses regardless of what happend in try, except



#difference between Type error and ValueError:
# Trying to convert a string that is not a number to an integer
#num = int("abc")


#ValueError: invalid literal for int() with base 10: 'abc'






# 1. exersice
try:
    user= float(input("enter product price"))
except ValueError as e:
    print("your number should be a float")
else:
    print(user)
finally:
    print("hello there")


#2. exersice
try:
    user = int(None)   # TypeError
except (ValueError, TypeError) as e:
    print(e)
finally:
    print("thanks")


#3.exersice Exercise 3: Use else Correctly

#Goal: Understand clean flow.

#Task:

#Only print confirmation if no error occurred.
try:
    price= float(input("enter product price"))
except ValueError as e:
    print("your number should be a float")
else:
    print(price)


#4.

import json
try:
    with open("orders.json","r") as file:
        orders = json.load(file)
        print(orders)
except FileNotFoundError:
    print("file not found")
finally:
    print("file operation attempted")


#5.

def Number(number):
    if number < 0:
        raise ValueError("number should be a positive integer")

try:
    Number(-5)
except ValueError as e:
    print(e)

#6.
customers = ["C001", "C002", "C003"]

# Exercise 6: Prevent duplicate customers

# Step 1: Existing customers (list of IDs)
def add_customer(customers_list,new_id):
    if new_id in customers_list:
        raise KeyError(f"customers {new_id} already exists")
    else:
        customers_list.append(new_id)
        print(f"customer {new_id} added")

while True:
    new_id= input("enter customer id or press q to quit")
    if new_id.lower() == "q":
        break
    try:
        add_customer(customers,new_id)
    except KeyError:
        print(f"customer {new_id} isnt available")
    else:
        print(f"customer {new_id} added")
    finally:
        print("Operating")
        print(customers)


# 6.
products = ["P001", "P002", "P003"]
def add_product(products_list,new_product_id):
    if new_product_id in products_list:
        raise KeyError(f"products {new_product_id} already exists")
    else:
        products_list.append(new_product_id)
        print(f"product {new_product_id} added")

while True:

    new_product_id= input("enter product id or press q to quit")
    if new_product_id.lower() == "q":
        break
    try:
        add_product(products,new_product_id)
    except KeyError:
        print(f"product {new_product_id} isnt available")
    else:
        print(f"product {new_product_id} : congratulation")
    finally:
        print("Operating")
        print(products)


#7.
try:
    with open("orders.json","r") as file:
        orders = json.load(file)
except FileNotFoundError:
    print("file not found")
except JSONDecodeError:
    print("decode error")
else:
    print("orders file loaded successfully")
    print(orders)
finally:
    print("wait a minute please")

#7.
try:
    with open("producs.json","r") as file:
        products = json.load(file)
except FileNotFoundError:
    print("Product file not found.")
except JSONDecodeError:
    print("Product file is corrupted.")
else:
    print("Product file loaded successfully")
    print(products)
finally:
    print("Attempted to load product file.")

#8.


try:
    name = input("Product name: ")
    price = float(input("Price: "))
    if price <= 0:
        raise ValueError("Price must be positive.")
    quantity = int(input("Quantity: "))
except ValueError as e:
    print("Error:", e)
else:
    print("Product added successfully.")




