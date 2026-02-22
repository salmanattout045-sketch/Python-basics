import json
from os.path import exists

expenses = [
    {"name": "Ads", "category": "Marketing", "amount": 300},
    {"name": "Hosting", "category": "Tech", "amount": 50},
    {"name": "Domain", "category": "Tech", "amount": 15},
]
def filter_expenses(expenses, category=None, min_amount=0):
    filtered_expenses = []
    for expense in expenses:
        category_match = (category is None or expense["category"] == category)

        amount_match = expense["amount"] >= min_amount

        if category_match and amount_match:
            filtered_expenses.append(expense)
    return filtered_expenses

result = filter_expenses(expenses, category="Tech", min_amount=20)
print(result)

api_data = {
    "city": "London",
    "temperature": 12,
    "humidity": 80
}
def temprature(data):
    return f" weather in {data['city']} is {data['temperature']} degrees celsius and Humidity is {data['humidity']} %"

temp = temprature(api_data)
print(temp)

def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("you cant divide by zero")
divide = safe_divide(100,0)
print(divide)


def save_to_txt(message, file_name='output.txt'):
    with open(file_name, 'a') as f:
        f.write(message)  # write the whole message at once
    return message

# Example usage
long_message = """Hello World
This is a very long message
that spans multiple lines.
Everything will be saved as-is."""

txt = save_to_txt(long_message)
print(txt)

class Client:
    def __init__(self, name, email, balance):
        self.name = name
        self.email = email
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
          # optional

    def charge(self, amount):
        if self.balance >= amount:
            self.balance -= amount
              # optional
        else:
            print("amount cant be negative")  # prevent negative balance

    def get_summary(self):
        print(f"{self.name} has {self.balance} and his email is {self.email}")

# Example usage
client = Client("Salman", "salmanattout045@gmail.com", 100)
deposited = client.deposit(100)
print(deposited)
charged = client.charge(70)
client.deposit(100)  # balance now 200
#client.charge(70)    # balance now 130
client.get_summary()


import json
import os
class ApiCache:
    def __init__(self,filename="name_and_age.json"):
        self.filename = filename

    def save(self,data,filename):
        with open(filename,"w") as f:
            json.dump(data,f,indent=4)

    def load(self,):
        if self.exists(self):
            with open(self.filename,"r") as f:
                json_data = json.load(f)

    def exists(self):
        if os.path.exists(self.filename):
            return True
        else:
            print("file does not exist")
api_cache = ApiCache("name_and_age.json")
data_to_save = {"name":"salman","age":15}
api_cache.save(data_to_save)

print("file exists",api_cache.exists())





