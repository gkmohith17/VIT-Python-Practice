"""Mathav is anxiously awaiting some information. He was informed by his secret spy that he would learn of this after K weeks. Now that X days 
have passed, Mathav is growing impatient. Determine how many more days Mathav must wait to receive the information. It is certain that 
Mathav has not yet learned of the information."""

k=int(input("Enter the number of weeks: "))
x=int(input("Enter the number of days it has passed: "))
y=k*7
print("Madhav must wait for ",abs(y-x),"days")
