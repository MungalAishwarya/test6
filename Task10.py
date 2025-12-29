def CalPerdayAmt(salary,no_of_days):
    salary = salary * no_of_days
    return salary
def LeavsAmt(PerDayAmt,no_of_days):
    leavs=PerDayAmt*no_of_days
    return leavs
def FinalSalary(salary,LeavesAmt):
    salary = salary + LeavesAmt
    return salary
salary=float(input("Enter Salary:"))
LeavesAmt=float(input("Enter Leaves Amount:"))
FinalSalary=float(input("Final Salary is:"))
print("Enter Salary:",salary)
print("Enter Leaves Amount:",LeavesAmt)
print("Final Salary:",FinalSalary)




