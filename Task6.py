#W.A.Function to find final amount by taking lower Amt,Interest Amt as a input.
def FinalAmt(Lower_Amt,Iterest_Amt):
    finalAmt=Lower_Amt+Iterest_Amt
    print("Final Amt is:",finalAmt)
a=float(input("Enter lower Amount:"))
b=float(input("Enter Interest:"))
FinalAmt(a,b)