class Student:
    def __init__(self, name, course, year):
        self.name = name
        self.course = course
        self.year = year

    def introduction(self):
        return (f"{self.name} studies {self.course}, year {self.year}")

    def next_year(self):
        self.year = self.year + 1

xuan = Student("XY", "Software Engineering", 4)
ali = Student("Ali", "Business", 2)

print(xuan.introduction())
print(ali.introduction())

ali.next_year()

print(xuan.introduction())
print(ali.introduction())