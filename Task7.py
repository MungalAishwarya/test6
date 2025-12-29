#W.A.Function to find EMI by taking TotalAmt,Time period as input.
def EMI(TotalAmt,Duration):
    emi=TotalAmt/(Duration*12)
    print("EMI is:",emi)
a=float(input("Enter Total Amount:"))
b=int(input("Enter Time Period:"))
EMI(a,b)