import random

com_num =  random.randint(1, 100)

tries = 0

while True:
    user_input = int(input("What is your guess: "))
    tries += 1
    if user_input < com_num:
        print("Too low")
    elif user_input > com_num:
        print("Too high")
    else:
        print(f"Correct! You got it in {tries} tries")
        break