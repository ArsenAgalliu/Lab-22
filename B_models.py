class Teacher:
    def __init__(self, id, full_name, email):
        if id <= 0:
            raise ValueError("ID duhet të jetë > 0")
        if "@" not in email:
            raise ValueError("Email duhet të përmbajë '@'")
        self.id = id
        self.full_name = full_name
        self.email = email

    def assign_course(self, course):
        course.teacher = self


class Student:
    def __init__(self, id, full_name, grade):
        if id <= 0:
            raise ValueError("ID duhet të jetë > 0")
        if grade < 10 or grade > 12:
            raise ValueError("Nota duhet të jetë midis 10 dhe 12")
        self.id = id
        self.full_name = full_name
        self.grade = grade

    def enroll(self, course):
        course.add_student(self)


class Course:
    def __init__(self, code, title, capacity, teacher):
        if not title.strip():
            raise ValueError("Titulli nuk mund të jetë bosh")
        if capacity < 1:
            raise ValueError("Kapaciteti duhet të jetë ≥ 1")
        self.code = code
        self.title = title
        self.capacity = capacity
        self.teacher = teacher
        self.students = []

    def is_full(self):
        return len(self.students) >= self.capacity

    def add_student(self, student):
        if self.is_full():
            raise Exception("Kursi është i mbushur")
        if student in self.students:
            raise Exception("Studenti është tashmë i regjistruar")
        self.students.append(student)

    def remove_student(self, student):
        if student in self.students:
            self.students.remove(student)

    def __str__(self):
        return f"Course[{self.code}] {self.title} ({len(self.students)}/{self.capacity}) —\nTeacher: {self.teacher.full_name}"
