"""You have completed X core courses, Y university courses, and Z non-credit courses this semester.The distribution of credits for the courses is 
as follows: 
4 credits for passing each core course.
Each university course will get you three credits.
No credits are awarded for passing a non-credit course.
Report the number of credits you earned this semester, assuming you passed every course."""

x=int(input("Enter the number of core courses completed: "))
y=int(input("Enter the number of university courses completed: "))
z=int(input("Enter the number of non-credit courses this semester: "))

print("Total credits: ",x*4 + y*3)