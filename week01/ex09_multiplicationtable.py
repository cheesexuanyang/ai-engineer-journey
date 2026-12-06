number = int(input("What is your number: "))

for i in range(1, 13):
    new_number = i * number
    print(f"{number} x {i} = {new_number}")