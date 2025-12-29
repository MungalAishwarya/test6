def CalAmt(billamt,discount):
    discount=(billamt * discount)/100
    return discount
a=float(input("Enter Billamt:"))
b=float(input("Enter Discount Amount:"))
res=CalAmt(billamt=a,discount=b)
print("Discount Amount is",res)
