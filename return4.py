def Attendance_percentage(no_of_working,present_day):
    Attendance=(present_day/no_of_working)*100
    return Attendance
a=int(input("No. of Working Days:"))
b=int(input("No. of Present Days:"))
res=Attendance_percentage(a,b)
print("Attendance percentage is",res)