#Dictionaries Data Read.

menu = {"tea":30, "Coffee": 50, "Momo": 200, "Juice": 50}
# print(menu)
# print (menu.get("Coffeee"))

# print(list(menu.keys()))

# print(list(menu.values()))

# print(list(menu.items()))

list_menu = list(menu.items())
# print(list_menu)

# print(list_menu[0][1])

name, price = list_menu[0]
# print(f"{name} cost {price}")


# print (30 in menu.values())

# print(len(menu.values()))


# print(max(menu.values()))
# print(max(menu))
# print(min(menu.values()))
# print(sorted(menu))
# print(sorted(menu.values()))


ram = {"name": "Ram", "marks": [70,85,90]}

# print(ram['marks'])
# print(ram["marks"][1])

# ram["marks"].append(95)
# print(ram["marks"])
# ram["marks"].insert(0, 60)
# print(ram["marks"])
# ram["marks"].insert(2, 40)
# print(ram["marks"])



school = {
    "sita": {"age": 16, "city": "Pokhaara"},
    "ram": {"age": 17, "city": "Butwal"}
}

# print(school["sita"])

# print(school["sita"]["city"])

# print(list(school["ram"].items()))

# school ["sita"] = {"age":20, "city": "Mustang"}
# print(school)
# school ["ram"]["city"] = {"chitwan"}
# print(school)



# contacts = {"Ram": "9801111111",
#             "Sita": "9802222222"}
 
# name = input("New contact name: ")
# phone = input("Phone number: ")
# contacts[name] = phone          # add it
 
# print("All contacts:", contacts)
# print("Total:", len(contacts))
 
# find = input("Search a name: ")
# result = contacts.get(find, "Not found")
# print("Number:", result)

# ask_name = input("New Name:")
# removed = contacts.pop(ask_name)
# print("Contact Removed:",removed)

# print("Names:",list(contacts.keys()))


# prices = {"tea": 20, "coffee": 50,
#           "samosa": 25}
# prices["momo"] = 150            # new item
# print("Menu:", prices)
 
# item = input("What do you want? ")
# qty = int(input("How many? "))
 
# price = prices.get(item, 0)
# print("Price of one: Rs.", price)
# print("Total bill: Rs.", price * qty)
 
# # Your turn:
# # 1. cheapest: min(prices.values())
# # 2. costliest: max(prices.values())
# # 3. names A-Z: sorted(prices)



# print("Cheapest among all:",min(prices.values()))
# print("Cooliest among all:",max(prices.values()))
# print("In Sorted Order:", sorted(prices.values()))

name = input("Student name: ")
m = int(input("Maths: "))
s = int(input("Science: "))
e = int(input("English: "))
 
marks = {"maths": m, "science": s,
         "english": e}
report = {"name": name, "marks": marks}
 
print("===== REPORT CARD =====")
print("Name :", report["name"])
print("Marks:", report["marks"])
 


total = sum(marks.values())
average = round(total / len(marks), 1)
bestmark = max(marks.values())

print("Total Marks:", total)
print("Average Marks:", average)
print("Best Marks:", bestmark)