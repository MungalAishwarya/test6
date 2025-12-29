def CalfinalAmt(lowerAmt,interestAmt):
    finalAmt=lowerAmt+interestAmt
    return finalAmt
a=float(input("Enter lower Amount:"))
b=float(input("Enter interest:"))
res=CalfinalAmt(a,b)
print("final Amount is",res)