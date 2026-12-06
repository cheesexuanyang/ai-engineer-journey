word = input("Input a word: ").lower()
count = 0
vowels = ["a", "e", "i", "o", "u"]

for letter in word:
    if letter in vowels:
        count = count + 1
print(count) 