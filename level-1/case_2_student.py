class Student:
    def __init__(self, name, grade, score):
        self.name = name
        self.grade = grade
        self.score = score

    def passed(self):
        return self.score >= 60

    def add_bonus(self, points):
        self.score = min(100, self.score + points)


if __name__ == "__main__":
    students = [Student("Alice", "A", 92), Student("Bob", "C", 55)]
    students[1].add_bonus(10)
    for s in students:
        print(s.name, s.score, "lulus" if s.passed() else "belum lulus")
