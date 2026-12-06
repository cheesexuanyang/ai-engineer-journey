grade = int(input("Grade yourself from 0-100: "))

if 80 <= (grade) <= 100:
    print ("A")
elif 70 <= (grade) <= 79:
    print ("B")
elif 60 <= (grade) <= 69:
    print ("C")
elif 50 <= (grade) <= 59:
    print ("D")
else:
    print ("F")