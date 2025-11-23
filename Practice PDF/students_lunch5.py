"""Students have his lunch only between 1 pm and 3 pm (both inclusive). Given that the current time is X pm, find out whether it is lunchtime for 
the students."""
time=int(input("Enter time in 24hrs format: "))
if (1300<=time) and (time<=1500):
    print("It is lunchtime")
else:
    print("It is not lunchtime")
