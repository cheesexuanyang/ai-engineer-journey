numbers = [4, 8, 15, 16, 23, 42]

total = 0 
average = 0 

for i in numbers:
    total = i + total
average = total / len(numbers)
print(f"Total: {total}")
print(f"Average: {average}")