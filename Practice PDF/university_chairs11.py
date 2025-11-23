"""This year, X more students were added to the university, and each one would require a chair. The department has already provided Y chairs 
for the class. Determine the minimum number of new chairs that the department must purchase to ensure that each student has a seat. """
x=int(input("Enter the number of students added to the university: "))
y=int(input("Enter the number of chairs already provided: "))
if y > x :
    print("The minimun chairs requirement is: 0 ")
else:
    print("The minimun chairs requirement is: ",x-y)