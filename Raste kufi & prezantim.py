from models import Teacher, Student, Course

# Email pa '@'
try:
    t_invalid = Teacher(3, "Test Mësues", "testemail.com")
except ValueError as e:
    print(f"Gabim email: {e}")

# Capacity = 0
try:
    c_invalid = Course("INV101", "Invalid Course", 0, Teacher(4, "Valid Mësues", "valid@shkolla.al"))
except ValueError as e:
    print(f"Gabim kapaciteti: {e}")

# Regjistrim dy herë i të njëjtit student
t = Teacher(1, "Ardit Kola", "ardit.kola@shkolla.al")
c = Course("PY101", "Python Bazë", 2, t)
s = Student(10, "Elira Deda", 12)

try:
    c.add_student(s)
    c.add_student(s)  # Duplikim
except Exception as e:
    print(f"Gabim regjistrimi: {e}")
