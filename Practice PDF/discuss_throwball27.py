"""A player in the discus throw is allotted three throws, and the throw with the greatest distance counts toward their final score.
The distances for a player's three throws are provided to you. Identify the player's final score."""

li=[]
for i in range(3):
    x=int(input("Enter the distance the player throws: "))
    li.append(x)
print("Player's final score is",max(li))