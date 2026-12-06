numbers = [4, 8, 15, 16, 23, 42]

maximum = numbers[0]

for num in numbers:
    if maximum < num:  
        maximum = num
print(maximum)