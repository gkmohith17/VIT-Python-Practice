"""Sita has scored X marks in her test and Ram has scored Y marks in the same test. Sita is happy if she scored at least twice the marks of Ram’s 
score. Determine whether she is happy or not. """
x=int(input("enter the marks scored by sita "))
y=int(input("Enter the marks scored by ram "))
if x >= 2*y:
    print("She is happy")
else:
    print("She dies")