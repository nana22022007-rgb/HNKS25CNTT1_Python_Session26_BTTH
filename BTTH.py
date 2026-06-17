from abc import ABC,abstractmethod

class Employee(ABC):
    def __init__(self,employee_id,name):
        self.employee_id =employee_id
        self.name = name

    @abstractmethod
    def salary_employee(self):
        pass

    def display_inf(self):
        print(f'Tên nhân viên là {self.name} có mã nhân viên {self.employee_id}')

class FullTimeEmployee(Employee):
    def __init__(self, employee_id, name,base_salary,bonus):
        super().__init__(employee_id, name)
        self.base_salary = base_salary
        self.bonus = bonus

    def salary_employee(self):
        salary = self.base_salary+self.bonus
        return salary

class PartTimeEmployee(Employee):
    def __init__(self, employee_id, name, working_hours, hourly_rate):
        super().__init__(employee_id, name)
        self.working_hours = working_hours
        self.hourly_rate = hourly_rate
    
    def salary_employee(self):
        salary = self.working_hours*self.hourly_rate
        return salary

class InternEmployee(Employee):
    def __init__(self, employee_id, name,allowance):
        super().__init__(employee_id, name)
        self.allowance = allowance

    def salary_employee(self):
        return self.allowance
    
employees = [
    FullTimeEmployee("E001", "Nguyen Van A", 15000000, 3000000),
    PartTimeEmployee("E002", "Tran Thi B", 80, 50000),
    InternEmployee("E003", "Le Van C", 3000000)
]

def display_employees(employees):
    print('--- DANH SÁCH NHÂN VIÊN ---')
    for item in employees:
        item.display_inf()

def display_salaries(employees):
    total = 0
    for item in employees:
        total += item.salary_employee()
    print('tổng tiền của nhân viên',total)
    
def menu():
    while True:
        print("""
=== EMPLOYEE SALARY MANAGER ===
1. Xem danh sách nhân viên
2. Tính lương toàn bộ nhân viên
3. Thoát chương trình
================================
""")
        choice = input('Chọn chức năng (1-3):')
        if choice == '1':
            display_employees(employees)
        elif choice == '2':
            display_salaries(employees)
        elif choice == '3':
            print('Thoát chương trình thành công!')
            break
        else:
            print('Lựa chọn không hợp lệ. Vui lòng thử lại.')

menu()
    



        