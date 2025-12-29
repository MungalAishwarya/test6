def CalfinalBill(BillAmt,DAmt):
    DAmt=(BillAmt*DAmt)/100
    finalBill=BillAmt-DAmt
    return finalBill
a=float(input("Enter Bill Amount:"))
b=float(input("Enter Discount Amount:"))
res=CalfinalBill(a,b)
print("Final Bill Amount is",res)
