class Teacher:
    def __init__(self, id: int, full_name: str, email: str):
        self.id = id
        self.full_name = full_name
        self.email = email

    def assign_course(self, course):
        course.teacher = self


class Student:
    def __init__(self, id: int, full_name: str, grade: int):
        self.id = id
        self.full_name = full_name
        self.grade = grade

    def enroll(self, course):
        course.add_student(self)


class Course:
    def __init__(self, code: str, title: str, capacity: int, teacher: Teacher):
        self.code = code
        self.title = title
        self.capacity = capacity
        self.teacher = teacher
        self.students = []

    def add_student(self, student: Student):
        if student not in self.students and not self.is_full():
            self.students.append(student)

    def remove_student(self, student: Student):
        if student in self.students:
            self.students.remove(student)

    def is_full(self) -> bool:
        return len(self.students) >= self.capacity


class Enrollment:
    def __init__(self, course: Course, student: Student):
        self.course = course
        self.student = student
