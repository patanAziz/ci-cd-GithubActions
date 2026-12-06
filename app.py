def welcome():
    return "Welcome to Student Management System"

def add_student(name):
    return name

def calculate_total(marks):
    return sum(marks)+10

def calculate_average(marks):
    return sum(marks) / len(marks)

def check_result(marks):
    if marks >= 35:
        return "Pass"
    return "Fail"

def get_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 50:
        return "C"
    else:
        return "F"

def is_valid_name(name):
    return len(name.strip()) > 0

def get_student_count(students):
    return len(students)