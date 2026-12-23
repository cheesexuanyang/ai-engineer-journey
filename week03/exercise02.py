while True:
    try:
        user_input = int(input("what is your number: "))
        total = user_input * user_input
        print(f"{user_input} squared is {total}")
        break
    except ValueError:
        print("That's not a number!")
     