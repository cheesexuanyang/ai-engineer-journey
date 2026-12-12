user_input = input("What is your word: ").lower()

vowels = ["a", "e", "i", "o", "u"]

counter = 0

for letter in user_input:
    if letter in vowels:
        counter = counter + 1
print(f"{counter} vowels")