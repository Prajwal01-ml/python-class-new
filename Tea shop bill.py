prices = {"tea": 20, "coffee": 50,
          "samosa": 25}
prices["momo"] = 150            # new item
print("Menu:", prices)
 
item = input("What do you want? ")
qty = int(input("How many? "))
 
price = prices.get(item, 0)
print("Price of one: Rs.", price)
print("Total bill: Rs.", price * qty)
 
# Your turn:
# 1. cheapest: min(prices.values())
# 2. costliest: max(prices.values())
# 3. names A-Z: sorted(prices)



print("Cheapest among all:",min(prices.values()))
print("Cooliest among all:",max(prices.values()))
print("In Sorted Order:", sorted(prices.values()))
