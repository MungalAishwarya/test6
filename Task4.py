#W.A. fuction to find Attendance percentage by taking number of working ,present days.
def Attendance_Percentage(No_of_working,Present_day):
    Attendance=(Present_day/No_of_working)*100
    print("Attendance percentage is:",Attendance,"%")
a=int(input("No. of Working days:"))
b=int(input("No. of Present days:"))
Attendance_Percentage(a,b)