sentence = input("Please input a sentence: ").lower()
letter = input("Please input a letter: ").lower()

result = 0 

for i in sentence:
    if i == letter:
        result = result + 1
print(result)
