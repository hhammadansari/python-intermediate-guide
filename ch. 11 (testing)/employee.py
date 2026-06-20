class Employee:
    '''Employee with first_name, last_name, annual_salary'''
    def __init__(self, first_name, last_name, annual_salary):
        self.first_name = first_name
        self.last_name = last_name
        self.annual_salary = annual_salary
    
    def give_raise(self, salary_raise = 5000):
        self.salary_raise = salary_raise
        self.annual_salary += salary_raise
        print(f'{salary_raise}rs added to the Annual Salary')

emp1 = Employee('hamad', 'ansari', 120000)
emp1.give_raise(25000)