class Student:
    count = 0
    def __init__(self, name, group):
        self.name = name
        self.group = group
        self.grades = []
        Student.count += 1
    
    def add_grade(self, score):
        try:
            if score >= 0 and score <= 100:
                self.grades.append(score)

            else:
                raise ValueError

        except ValueError:
            print("Bal 0-100 arasinda olmalidir")

    def average(self):
        total = 0
        if self.grades:
            for score in self.grades:
                total += score

            return total / len(self.grades)

        else:
            return 0

    def letter(self):
        if self.average() >= 90:
            return "A"
        elif self.average() >= 80:
            return "B"
        elif self.average() >= 70:
            return "C"
        elif self.average() >= 60:
            return "D"
        else:
            return "F"

    def report(self):
        return f"{self.name} ({self.group}): orta {self.average():.2f}, qiymet {self.letter()}"


stu_1 = Student("Aysel", "P-102")
stu_2 = Student("Lale", "P-102")

stu_1.add_grade(80)
stu_1.add_grade(94)
stu_1.add_grade(100)

print(stu_1.report())
print(f"Telebelerin sayi: {Student.count}")