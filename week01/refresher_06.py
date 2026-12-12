numbers = [4, 8, 15, 16, 23, 42]

largest = numbers[0]

for i in numbers:
    if largest < i:
        largest = i
print(largest)
