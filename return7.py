def EMI(TotalAmt,duration):
    emi=TotalAmt/(duration*12)
    return emi
a=float(input("Enter Total Amount:"))
b=int(input("Enter Time period:"))
res=EMI(a,b)
print("EMI is",res)