words = ["cat", "elephant", "dog", "giraffe", "ant"]

largest = words[0]

for letter in words:
    if len(letter) > len(largest):
        largest = letter
print(largest)