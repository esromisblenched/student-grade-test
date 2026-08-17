student_grades = [{"name": "Esrom", "score": 96}, {"name": "Aiden", "score": 78}, {"name": "John", "score": 54}, {"name": "Mia", "score": 87}, {"name": "Peter", "score": 91}]


def calculate_average_grade(grades):
    total = sum(student["score"] for student in grades)
    return total / len(grades) if grades else 0
print("Mr. Gnanarajah's Gr. 10 class average is: ", calculate_average_grade(student_grades))

max_score = max(student["score"] for student in student_grades)
print("The highest scoring grade in this class is: ", max_score)

min_score = min(student["score"] for student in student_grades)
print("The lowest scoring grade in this class is:  ", min_score)

student_name = input("Which student do you want to check the grade for? ")
for student in student_grades:
    if student_name == "Esrom":
        print("Esrom's grade is: ", student.get("score"))
    elif student_name == "Aiden":
        print("Aiden's grade is: ", student.get("score"))
    elif student_name == "John":
        print("John's grade is: ", student.get("score"))
    elif student_name == "Mia":
        print("Mia's grade is: ", student.get("score"))
    elif student_name == "Peter":
        print("Peter's grade is: ", student.get("score"))
    else:
        print("This student is not in the class.")