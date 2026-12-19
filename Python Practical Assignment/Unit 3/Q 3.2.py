#Name : NAVEEN KUMAR, ERP ID: RU-25-10872, UNIT 3, Q.No. 3.2

class Employee:
    def __init__(self, name, department, base_salary):
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary


class FullTimeEmployee(Employee):
    def __init__(self, name, department, base_salary, hra, da, bonus):
        super().__init__(name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, name, department, rate, hours):
        super().__init__(name, department, 0)
        self.rate = rate
        self.hours = hours

    def calculate_salary(self):
        return self.rate * self.hours


class Intern(Employee):
    def __init__(self, name, department, stipend, attendance):
        super().__init__(name, department, 0)
        self.stipend = stipend
        self.attendance = attendance

    def calculate_salary(self):
        return self.stipend * self.attendance / 100


employees = []

# Full Time Employee
employees.append(
    FullTimeEmployee("Rahul", "IT", 30000, 5000, 3000, 2000)
)

# Part Time Employee
employees.append(
    PartTimeEmployee("Aman", "HR", 500, 40)
)

# Intern
employees.append(
    Intern("Naveen", "Development", 10000, 90)
)

# Payroll Report
total = 0

print("\n===== MONTHLY PAYROLL REPORT =====")

for emp in employees:
    salary = emp.calculate_salary()

    print("\nName:", emp.name)
    print("Department:", emp.department)
    print("Salary:", salary)

    total += salary

print("\nTotal Expenditure:", total)
