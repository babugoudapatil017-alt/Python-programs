employee_name = input("Enter Employee Name: ")
employee_id = input("Enter Employee ID: ")
basic_salary = float(input("Enter Basic Salary: "))

hra = basic_salary * 20 / 100
da = basic_salary * 10 / 100
pf = basic_salary * 12 / 100

net_salary = basic_salary + hra + da - pf

print("\n------ Salary Summary ------")
print("Employee Name   :", employee_name)
print("Employee ID     :", employee_id)
print("Basic Salary    :", basic_salary)
print("HRA (20%)       :", hra)
print("DA (10%)        :", da)
print("PF (12%)        :", pf)
print("Net Salary      :", net_salary)
input("\nPress Enter to exit...")