def CalMonthsal(Asalary):
    Msalary=Asalary/12
    return Msalary
Asal=int(input("Enter Annual Salary:"))
print("Annual Salary:",Asal)
res=CalMonthsal(Asal)
print("Months Salary:",res)