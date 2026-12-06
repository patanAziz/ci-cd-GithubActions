from app import (
    welcome,
    add_student,
    calculate_total,
    calculate_average,
    check_result,
    get_grade,
    is_valid_name,
    get_student_count
)


# Test Case 1
def test_welcome():
    assert welcome() == "Welcome to Student Management System"


# Test Case 2
def test_add_student():
    assert add_student("Rahul") == "Rahul"


# Test Case 3
def test_calculate_total():
    assert calculate_total([80, 90, 70]) == 240


# Test Case 4
def test_calculate_average():
    assert calculate_average([80, 90, 70]) == 80


# Test Case 5
def test_check_result_pass():
    assert check_result(75) == "Pass"


# Test Case 6
def test_check_result_fail():
    assert check_result(25) == "Fail"


# Test Case 7
def test_get_grade():
    assert get_grade(95) == "A"


# Test Case 8
def test_invalid_name():
    assert is_valid_name("   ") == False


# Test Case 9
def test_student_count():
    assert get_student_count(["Rahul", "Amit", "John"]) == 3