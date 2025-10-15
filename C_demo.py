from models import Teacher, Student, Course

# 1. Dataset testimi
t1 = Teacher(1, "Ardit Kola", "ardit.kola@shkolla.al")
t2 = Teacher(2, "Elona Hoxha", "elona.hoxha@shkolla.al")

c1 = Course("PY101", "Python Bazë", 2, t1)
c2 = Course("DB102", "Baza të të Dhënave", 3, t1)
c3 = Course("WD103", "Web Design", 2, t2)

students = [
    Student(10, "Elira Deda", 12),
    Student(11, "Klodian Meta", 11),
    Student(12, "Ardi L.", 10),
    Student(13, "Sara Tufa", 11),
    Student(14, "Bledi K.", 12),
    Student(15, "Ina M.", 10)
]

# 2. Regjistrime (përfshi tejkalim kapaciteti)
c1.add_student(students[0])
c1.add_student(students[1])
try:
    c1.add_student(students[2])  # tejkalim
except Exception as e:
    print(f"Tejkalim kapaciteti për PY101: {e}")

c2.add_student(students[2])
c2.add_student(students[3])

c3.add_student(students[4])
c3.add_student(students[5])

# 3. Raportet

def report_courses(courses):
    print("KURSET:")
    for course in courses:
        student_names = ", ".join(s.full_name for s in course.students)
        print(f"- {course.code} \"{course.title}\" — {len(course.students)}/{course.capacity} studentë: {student_names}")
    print()

def report_teachers(teachers, courses):
    print("MËSUESIT:")
    for teacher in teachers:
        teacher_courses = [c.code for c in courses if c.teacher == teacher]
        print(f"- {teacher.full_name}: {', '.join(teacher_courses)}")
    print()

def report_max_min(courses):
    sorted_courses = sorted(courses, key=lambda c: len(c.students))
    max_course = sorted_courses[-1]
    min_course = sorted_courses[0]
    print("MAKS/MIN:")
    print(f"- Max: {max_course.code} ({len(max_course.students)})")
    print(f"- Min: {min_course.code} ({len(min_course.students)})")
    print()

# 4. Funksione ndihmëse

def find_student_by_name(students, query):
    return [s for s in students if query.lower() in s.full_name.lower()]

def courses_for_student(student, courses):
    return [c for c in courses if student in c.students]

# 5. Ekzekutim raporte
all_courses = [c1, c2, c3]
all_teachers = [t1, t2]

report_courses(all_courses)
report_teachers(all_teachers, all_courses)
report_max_min(all_courses)

# 6. Testim funksione ndihmëse
print("Kërkim për 'Elira':")
found = find_student_by_name(students, "Elira")
for s in found:
    print(f"- {s.full_name}")

print("\nKurse për Klodian Meta:")
klodian_courses = courses_for_student(students[1], all_courses)
for c in klodian_courses:
    print(f"- {c.code} {c.title}")
