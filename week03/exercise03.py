import json

with open("shop.json", "r") as file:
    loaded = json.load(file)

item = input("What is your item called: ")
price = int(input("What is your price: "))
loaded[item] = price

with open("shop.json", "w") as file:
    json.dump(loaded, file)

print(loaded)