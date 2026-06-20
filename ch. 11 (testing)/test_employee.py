import pytest
from employee import Employee

@pytest.fixture
def employee_testing():
    '''A clone employee for testing'''
    emp = Employee('donnie', 'darko', 200000)
    return emp

def test_give_default_raise(employee_testing):
    employee_testing.give_raise()
    assert employee_testing.annual_salary == 205000

def test_give_custom_raise(employee_testing):
    employee_testing.give_raise(10000)
    assert employee_testing.annual_salary == 210000