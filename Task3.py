#W.A.fuction to find final bill by taking billamt,discountamt as input.
def CalfinalBill(BillAmt,DAmt):
    DAmt=(BillAmt*DAmt)/100
    FinalBill=BillAmt-DAmt
    print("Final Bill is:",FinalBill)
a=float(input("Enter Bill Amount:"))
b=float(input("Enter Discount Amount:"))
CalfinalBill(a,b)