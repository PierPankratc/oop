class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, feedback):
        
        if not isinstance(feedback, int) or feedback not in range(1, 11):  
            return "Оценка должна быть от 1 до 10."
        
        if not isinstance(lecturer, Lecturer):
            return 'Ошибка: оценку можно ставить только лектору'
        
        if course not in self.courses_in_progress:
            return 'Вы не изучаете данный курс'
        
        if course not in lecturer.courses_attached:
            return 'Ошибка: лектор не ведет этот курс'
        
        if course in lecturer.grades:
            lecturer.grades[course].append(feedback)
        else:
            lecturer.grades[course] = [feedback]

    def middle_grade(self):
       
        if not self.grades:
            return 0
        all_grades = []
        for course_grades in self.grades.values():
            all_grades.extend(course_grades)
        return round(sum(all_grades) / len(all_grades), 1)
        
    def __str__(self):

        courses_in_progress = ', '.join(self.courses_in_progress) if self.courses_in_progress else 'Нет'
        finished_courses = ', '.join(self.finished_courses) if self.finished_courses else 'Нет'
        
        return (f'Имя: {self.name}\n'
                f'Фамилия: {self.surname}\n'
                f'Средняя оценка за домашние задания: {self.middle_grade()}\n'
                f'Курсы в процессе изучения: {courses_in_progress}\n'
                f'Завершенные курсы: {finished_courses}')

    def __lt__(self, other):
        if not isinstance(other, Student):
            return 0
        return self.middle_grade() < other.middle_grade()
    
    def __le__(self, other):
        if not isinstance(other, Student):
            return 0
        return self.middle_grade() <= other.middle_grade()
    
    def __eq__(self, other):
        if not isinstance(other, Student):
            return 0
        return self.middle_grade() == other.middle_grade()
    
    def __ne__(self, other):
        if not isinstance(other, Student):
            return 0
        return self.middle_grade() != other.middle_grade()
    
    def __gt__(self, other):
        if not isinstance(other, Student):
            return 0
        return self.middle_grade() > other.middle_grade()
    
    def __ge__(self, other):
        if not isinstance(other, Student):
            return 0
        return self.middle_grade() >= other.middle_grade()   


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []
        
    def rate_hw(self, student, course, grade):
        return 'Ошибка: только проверяющий может выставлять оценки студентам'


class Lecturer(Mentor): 
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def rate_hw(self, student, course, grade):
        return 'Лекторы не могут ставить оценки студентам.'
    
    def middle_grade(self):
        if not self.grades:
            return 0
        all_grades = []
        for grade in self.grades.values():
            all_grades.extend(grade)
        return round(sum(all_grades) / len(all_grades), 1)

    def __str__(self):
        return (f'Имя: {self.name}\n'
                f'Фамилия: {self.surname}\n'
                f'Средняя оценка за лекции: {self.middle_grade()}')
    
    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return 0
        return self.middle_grade() < other.middle_grade()
    
    def __le__(self, other):
        if not isinstance(other, Lecturer):
            return 0
        return self.middle_grade() <= other.middle_grade()
    
    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return 0
        return self.middle_grade() == other.middle_grade()
    
    def __ne__(self, other):
        if not isinstance(other, Lecturer):
            return 0
        return self.middle_grade() != other.middle_grade()
    
    def __gt__(self, other):
        if not isinstance(other, Lecturer):
            return 0
        return self.middle_grade() > other.middle_grade()
    
    def __ge__(self, other):
        if not isinstance(other, Lecturer):
            return 0
        return self.middle_grade() >= other.middle_grade()


class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)

    def rate_hw(self, student, course, grade):

        if not isinstance(student, Student):
            return 'Ошибка: передан не студент'
        
        if course not in self.courses_attached:
            return 'Ошибка: Человек не ведет этот курс'
        
        if course not in student.courses_in_progress:
            return 'Ошибка: студент не изучает данный курс'
        
        if not isinstance(grade, int) or grade not in range(1, 11):
            return "Ошибка: оценка должна быть от 1 до 10."
        
        if course in student.grades:
            student.grades[course].append(grade)
        else:
            student.grades[course] = [grade]
        
    def __str__(self):
        return f'Имя: {self.name}\nФамилия: {self.surname}'





lecturer_ivan = Lecturer('Иван', 'Иванов')
lecturer_paul = Lecturer('Павел', 'Кранов')

reviewer_petr = Reviewer('Пётр', 'Петров')
reviewer_sergey = Reviewer('Сергей', 'Бакин')

student_olga = Student('Алёхина', 'Ольга', 'Ж')
student_maria = Student('Воронова', 'Мария', 'Ж')

student_olga.courses_in_progress = ['Python', 'Java']
student_maria.courses_in_progress = ['Python']

lecturer_ivan.courses_attached = ['Python']
lecturer_paul.courses_attached = ['Python', 'C++']

reviewer_petr.courses_attached = ['Python', 'C++']
reviewer_sergey.courses_attached = ['Java']

print(student_olga.rate_lecture(lecturer_ivan, 'Python', 7))   # None
print(student_olga.rate_lecture(lecturer_ivan, 'Java', 8))     # Ошибка: лектор не ведет этот курс
print(student_olga.rate_lecture(lecturer_paul, 'C++', 8))      # None
print(student_olga.rate_lecture(reviewer_petr, 'Python', 6))   # Ошибка: оценку можно ставить только лектору

print(f"\nОценки лектора Павла: {lecturer_paul.grades}")  # {'Python': [7], 'C++': [8]}

print(reviewer_petr.rate_hw(student_olga, 'Python', 9))   # None
print(reviewer_sergey.rate_hw(student_olga, 'Python', 5)) # Ошибка: рецензент не ведет этот курс
print(f"Оценки студентки Ольги: {student_olga.grades}")   # {'Python': [9]}

print(student_olga)
print(lecturer_paul)
print(reviewer_petr)

student_olga.rate_lecture(lecturer_ivan, 'Python', 9)
student_olga.rate_lecture(lecturer_ivan, 'Python', 8)
student_maria.rate_lecture(lecturer_ivan, 'Python', 10)

print(f"Средняя оценка лектора Ивана: {lecturer_ivan.middle_grade()}")
print(f"Средняя оценка лектора Павла: {lecturer_paul.middle_grade()}")
