def InterestAmt(Amt,Timeperiod,Interest):
    interest=(Amt*Timeperiod*Interest)/100
    return interest
a=float(input("Enter Amount:"))
b=float(input("Enter Timeperiod:"))
c=float(input("Enter Interest:"))
res=InterestAmt(a,b,c)
print("Interest Amount is",res)