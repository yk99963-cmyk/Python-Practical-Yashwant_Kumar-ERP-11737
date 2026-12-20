# Name: Yashwant Kumar
# ERP: RU-25-11737
# Unit: 3
# Question: 3.2 - University Employee & Payroll System


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id:<6}{self.name:<12}{self.department:<12}{type(self).__name__:<18}"


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra_pct, da_pct, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra_pct, self.da_pct, self.bonus = hra_pct, da_pct, bonus

    def calculate_salary(self):
        return self.base_salary * (1 + (self.hra_pct + self.da_pct) / 100) + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours = hourly_rate, hours

    def calculate_salary(self):
        return self.hourly_rate * self.hours


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        return self.base_salary * (self.attendance_pct / 100)


staff = [
    FullTimeEmployee(101, "Amit", "CS", 50000, 20, 30, 5000),
    FullTimeEmployee(102, "Neha", "Maths", 45000, 20, 30, 4000),
    PartTimeEmployee(201, "Rahul", "Physics", 500, 80),
    PartTimeEmployee(202, "Sana", "CS", 600, 60),
    Intern(301, "Karan", "CS", 12000, 90),
    Intern(302, "Pooja", "Maths", 10000, 75),
]

print("=" * 60)
print("MONTHLY PAYROLL REPORT".center(60))
print("=" * 60)
print(f"{'ID':<6}{'Name':<12}{'Dept':<12}{'Type':<18}{'Salary':>10}")
total = 0
for e in staff:                       # polymorphism
    sal = e.calculate_salary()
    total += sal
    print(e.display_info() + f"{sal:>10.2f}")
print("-" * 60)
print(f"{'Total Expenditure':<48}{total:>10.2f}")
