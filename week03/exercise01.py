first_goal = input("What is your first goal: ")
second_goal = input("What is your second goal: ")
third_goal = input("What is your third goal: ")

with open("goals.txt", "a") as file:
    file.write(f"{first_goal}\n{second_goal}\n{third_goal}\n")

with open("goals.txt", "r") as file:
    content = file.read()
    print(content)