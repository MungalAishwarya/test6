def CalRupees_Amt(dollers):
    rupees=dollers*83
    return rupees
a=int(input("Enter amount in dollers:"))
res=CalRupees_Amt(a)
print("Ruppes amount is:",res)