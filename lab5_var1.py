"""Вариант 11"""
import struct
class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade
    def __str__(self):
        return f"Имя: {self.name}, возраст: {self.age}, оценка: {self.grade}"
student_format = "30sii"
student_size = struct.calcsize(student_format)
def write_students_to_binary_file(filename, students):
    with open(filename, "wb") as file:
        for student in students:
            name_bytes = student.name.encode("utf-8")
            name_bytes = name_bytes[:30]
            name_bytes = name_bytes.ljust(30, b"\0")
            data = struct.pack(
                student_format,
                name_bytes,
                student.age,
                student.grade
            )
            file.write(data)
def read_students_from_binary_file(filename):
    students = []
    with open(filename, "rb") as file:
        while True:
            data = file.read(student_size)
            if not data:
                break
            name_bytes, age, grade = struct.unpack(student_format, data)
            name = name_bytes.decode("utf-8").rstrip("\0")
            student = Student(name, age, grade)
            students.append(student)
    return students
students = [
    Student("Ivan", 18, 5),
    Student("Petr", 19, 4),
    Student("Anna", 18, 5),
    Student("Maria", 20, 4),
    Student("Oleg", 19, 3),
    Student("Dmitry", 21, 5),
    Student("Elena", 18, 4),
    Student("Alexey", 20, 5),
    Student("Sofia", 19, 5),
    Student("Nikita", 18, 3),
    Student("Roman", 21, 4),
    Student("Olga", 20, 5),
    Student("Sergey", 19, 4),
    Student("Viktor", 22, 3),
    Student("Alina", 18, 5),
    Student("Kirill", 20, 4),
    Student("Maksim", 21, 5),
    Student("Polina", 19, 4),
    Student("Artem", 18, 3),
    Student("Daria", 20, 5)
]
filename = "students.bin"
print("Запись студентов в бинарный файл...")
write_students_to_binary_file(filename, students)
print("Данные успешно записаны в файл", filename)
print()
print("Чтение студентов из бинарного файла...")
read_students = read_students_from_binary_file(filename)
print()
print("Список студентов из файла:")
for i, student in enumerate(read_students, start=1):
    print(f"{i}. {student}")