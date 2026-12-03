class Student:
    def __init__(self, name, grade, score):
        self.name = name
        self.grade = grade
        self.score = score

    def passed(self):
        return self.score >= 60


print(Student("Alice", "A", 92).passed())  # True
print(Student("Bob", "C", 55).passed())    # False