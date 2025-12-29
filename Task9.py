def Total(s1,s2,s3):
    CalTotal=s1+s2+s3
    return CalTotal
def Average(Total):
    CalAvg=Total/3
    return CalAvg
s1=int(input("Enter subject-1 marks:"))
s2=int(input("Enter subject-2 marks:"))
s3=int(input("Enter subject-3 marks:"))
Total=Total(s1,s2,s3)
Avrage=Average(Total)
print("Total Of Student Marks is:",Total)
print("Average Of Student Marks is:",Avrage)