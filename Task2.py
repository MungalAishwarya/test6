#W.A.Function to find discount ammount by taking billAmt,discount as input.
def CaldAmt(BillAmt,Discount):
    DiscountAmount =(BillAmt*Discount)/100
    print("Discount Amount is:",DiscountAmount)
a=float(input("Enter Bill Amount:"))
b=float(input("Enter Discount Amount:"))
CaldAmt(a,b)

