prices = {"shirt": 25, "jeans": 60, "jacket": 90, "cap": 18, "socks": 8}

total = 0

maximum = prices["shirt"]

for item, price in prices.items():
    print(f"{item}: ${price}")
    total = total + price
    if price > maximum:
        maximum = price
        max_item = item
print(f"Most expensive {max_item}")
print(f"Total: ${total}")

