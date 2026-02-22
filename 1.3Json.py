import json

# Original JSON string
person_json = '{"name": "salman", "surname": "attout" ,"age": 20 }'

# Decode JSON string into Python dict
person = json.loads(person_json)   #loads is when python aceses json but still uses it in python
print(person_json)
print(type(person))
print(person["name"])

# Modify age
person["age"] = 14

# Encode back to JSON string
new_person_json = json.dumps(person) #so from now on we'll use only new_person cause we only now want to use person in form of json file
print(new_person_json)
print(type(new_person_json))





# Save JSON to file
with open('person.json', 'w') as json_file:
    json_file.write(person_json)
    print("saved successfully")






# Read JSON from file and convert to Python dict
with open('person.json', 'r') as json_file:
    person_converted = json.load(json_file)

    name = person_converted["name"]
    surname = person_converted["surname"]
    age = person_converted["age"]
    print(f"{name} {surname} is {age} years old")

print('----------------------------------')

# Modify data and save again
person_converted.update({
    'name': 'david',
    'hobbies': ["programming", "technology"]
})



with open('person.json', 'w') as json_file:
    new_person_json = json.dumps(person_converted, indent=2, sort_keys=True)
    json_file.write(new_person_json)
    print("saved successfully")


import json

# People
people = {
    "name": ["salman","adam","jakub","amina","piotrek"],
    "surname": ["attout","attout","abel","attout","balsam"],
    "age": [14,12,14,4,14]
}

# Products
products = {
    "name": ["Laptop", "Smartphone", "Tablet", "Monitor", "Keyboard"],
    "brand": ["Dell", "Samsung", "Apple", "LG", "Logitech"],
    "price": [1200, 800, 600, 300, 50]
}

# Save people
with open("people.json", "w") as file:
    json.dump(people, file, indent=2)

# Save products
with open("products.json", "w") as file:
    json.dump(products, file, indent=2)

# Load people
with open("people.json", "r") as file:
    people_data = json.load(file)

for i in range(len(people_data["name"])):
    print(f"{people_data['name'][i]} {people_data['surname'][i]} is {people_data['age'][i]} years old")

# Load products
with open("products.json", "r") as file:
    products_data = json.load(file)

for i in range(len(products_data["name"])):
    print(f"{products_data['name'][i]} {products_data['brand'][i]} costs ${products_data['price'][i]}")


name_and_age= {
    "name":["mohamad","marta","salman","babcia","amina","piotrek"] ,
    "age":[31,30,23,45,3,13,]
}




with open("name_and_age.json", "w") as file:
    json.dump(name_and_age, file, indent=2)


with open("name_and_age.json", "r") as file:
    name_and_age_data = json.load(file)

print(name_and_age_data)




import json

with open("name_and_age.json", "r") as file:
    name_and_age = json.load(file)

young_people = []

for i in range(len(name_and_age["name"])):
    if name_and_age["age"][i] < 30:
        young_people.append({
            "name": name_and_age["name"][i],
            "age": name_and_age["age"][i]
        })

print("people under 30")
print(young_people)






