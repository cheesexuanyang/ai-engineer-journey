shop1 = {"shirt": 25, "jeans": 60, "jacket": 90, "cap": 18, "socks": 8}
shop2 = {"hoodie": 55, "tee": 20, "shorts": 30}

def get_total(prices):
    total = 0
    for item, price in prices.items():
        total = price + total
    return total

def most_expensive(prices):
    max_price = 0
    max_item = ""
    for item, price in prices.items():
        if price > max_price:
            max_price = price
            max_item = item
    return max_item

print(get_total(shop1))        # 201
print(most_expensive(shop1))   # jacket
print(get_total(shop2))        # 105
print(most_expensive(shop2))   # hoodie