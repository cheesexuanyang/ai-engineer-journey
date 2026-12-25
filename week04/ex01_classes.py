class Student:
    def __init__(self, name, course, year):
        self.name = name
        self.course = course
        self.year = year

Xuan = Student("XY", "Software Engineering", 4)
Ali = Student("Ali", "Business", 2)

print(f"{Xuan.name} studies {Xuan.course}, year {Xuan.year + 1}")
print(f"{Ali.name} studies {Ali.course}, year {Ali.year}")