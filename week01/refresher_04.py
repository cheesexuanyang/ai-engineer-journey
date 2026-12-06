score = int(input("Please input your score: "))

if score > 100 or score < 0:
    print("Invalid")
elif score >= 50:
    print("Pass")
else:
    print("Fail")