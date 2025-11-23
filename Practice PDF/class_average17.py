"""Write a python program to find class average of N student for the subject: Python Programming.
Input validation: If the user enters wrong input like value more than 100 or less than 0 display wrong entry
Output: Find the class average for all N student"""

n=int(input("Enter the number of students: "))
sum=0
for i in range(n):
    val=int(input("Enter the marks: "))
    if val < 100 and val > 0:
        sum=sum+val
        avg=sum/n
    else:
        print("Wrong entry")
print("Class Average: ",avg)