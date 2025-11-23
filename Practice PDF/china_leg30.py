"""Somewhere in China, a biochemical lab is producing chicken with X legs and duck with Y legs. A farm connected to the lab can only have one 
type of bird.
Given that the farm's birds have a total of Z legs:
If the farm can only have chickens and no ducks, print CHICKEN.
If the farm can only have ducks and no chickens, print DUCK.
If the farm can have either chickens or ducks, print ANY.
If the farm cannot have chickens or ducks, print NONE."""

x = int(input("Enter the number of legs for a chicken: "))
y = int(input("Enter the number of legs duck has: "))
z = int(input("Enter the number of total legs in farm; "))
if x == z:
    print("Chicken")
if y == z:
    print("DUCK")
if x == z and y == z :
    print("ANY")
else:
    print("NONE")
