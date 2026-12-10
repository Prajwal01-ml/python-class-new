

contacts = {"Ram": "9801111111",
            "Sita": "9802222222"}
 
name = input("New contact name: ")
phone = input("Phone number: ")
contacts[name] = phone          # add it
 
print("All contacts:", contacts)
print("Total:", len(contacts))
 
find = input("Search a name: ")
result = contacts.get(find, "Not found")
print("Number:", result)

ask_name = input("Name to remove:")
removed = contacts.pop(ask_name)
print("Contact Removed:",removed)

print("Names:",list(contacts.keys()))