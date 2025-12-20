# Zadanie 1

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def is_passed(self):
        mean = sum(self.marks) / len(self.marks)
        return True if mean > 50 else False


stud1 = Student('Ala', [20, 30, 40, 50])
stud2 = Student('Ola', [50, 60, 70, 80])

print(stud1.is_passed())
print(stud2.is_passed())
