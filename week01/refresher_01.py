numbers = [12, 7, 25, 3, 18]

min = numbers[4]

for num in numbers:
    if min > num:
        min = num
print(min)