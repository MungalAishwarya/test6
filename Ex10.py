def CalBillAmt(pcost,amt):
    BillAmt=pcost*amt
    print('BillAmt is  :',BillAmt)
a=float(input('Enter pcost:'))
b=float(input('Enter qty:'))
CalBillAmt(a,b)