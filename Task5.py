#W.A.Function to find Interestamt by taking amount,timeperiod,rate of interest.
def InterestAmt(Amt,Timeperiod,Interest):
    interest=(Amt*Timeperiod*Interest)/100
    print("InterestAmt is:",interest)
a=float(input("Enter Amount:"))
b=float(input("Enter Timeperiod:"))
c=float(input("Enter Interest:"))
InterestAmt(a,b,c)
