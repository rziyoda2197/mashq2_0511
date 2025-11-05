class Student:
    def __init__(self, name, score=0):
        self.name = name
        self.score = score

    @property
    def grade(self):
        if self.score >= 90:
            return "A"
        elif self.score >= 80:
            return "B"
        elif self.score >= 70:
            return "C"
        elif self.score >= 60:
            return "D"
        else:
            return "F"

    @grade.setter
    def grade(self, value):
        grades = {"A": 95, "B": 85, "C": 75, "D": 65, "F": 50}
        if value in grades:
            self.score = grades[value]
        else:
            raise ValueError("Noto‘g‘ri baho harfi kiritildi!")

    def __str__(self):
        return f"Talaba: {self.name}, Ball: {self.score}, Baho: {self.grade}"


t1 = Student("Ali", 92)
t2 = Student("Madina", 78)
t3 = Student("Sardor")

print(t1)
print(t2)
print(t3)

t3.grade = "B"
print("\nBahodan keyin yangilangan natija:")
print(t3)
