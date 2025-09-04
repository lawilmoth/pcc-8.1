import pytest
import assignment

def test_return_hello():
    assert assignment.return_hello() == "hello"

def test_name_and_age_typical():
    assert assignment.name_and_age("Alice", 25) == "Alice is 25 years old and they will be 100 in 75 years"

def test_name_and_age_zero_age():
    assert assignment.name_and_age("Bob", 0) == "Bob is 0 years old and they will be 100 in 100 years"

def test_name_and_age_high_age():
    assert assignment.name_and_age("Charlie", 99) == "Charlie is 99 years old and they will be 100 in 1 years"

def test_default_name_with_name():
    assert assignment.default_name("Jane") == "Hello Jane"

def test_default_name_no_name():
    assert assignment.default_name() == "Hello John Doe"

def test_default_name_empty_string():
    assert assignment.default_name("") == "Hello "

def test_build_student_dict_all_args():
    result = assignment.build_student_dict("Dave", 20, 10)
    assert result == {"name": "Dave", "age": 20, "grade": 10}

def test_build_student_dict_default_grade():
    result = assignment.build_student_dict("Eve", 18)
    assert result == {"name": "Eve", "age": 18, "grade": 0}

def test_build_student_dict_grade_zero():
    result = assignment.build_student_dict("Frank", 22, 0)
    assert result == {"name": "Frank", "age": 22, "grade": 0}

def test_square_the_list_ints():
    assert assignment.square_the_list([1, 2, 3]) == [1, 4, 9]

def test_square_the_list_floats():
    assert assignment.square_the_list([1.5, 2.0]) == [2.25, 4.0]

def test_square_the_list_mixed():
    assert assignment.square_the_list([2, 3.5]) == [4, 12.25]

def test_square_the_list_empty():
    assert assignment.square_the_list([]) == []

def test_using_args_prints(capsys):
    assignment.using_args(1, "a", 3.5)
    captured = capsys.readouterr()
    assert "1" in captured.out
    assert "a" in captured.out
    assert "3.5" in captured.out

def test_using_args_no_args(capsys):
    assignment.using_args()
    captured = capsys.readouterr()
    assert captured.out == ""

def test_using_kwargs_typical():
    result = assignment.using_kwargs(name="Grace", age=30, grade=12)
    assert result == "Grace is 30 years old and in grade 12"

def test_using_kwargs_missing_grade():
    result = assignment.using_kwargs(name="Heidi", age=15, grade=0)
    assert result == "Heidi is 15 years old and in grade 0"

def test_using_kwargs_extra_keys():
    result = assignment.using_kwargs(name="Ivan", age=40, grade=8, extra="ignored")
    assert result == "Ivan is 40 years old and in grade 8"