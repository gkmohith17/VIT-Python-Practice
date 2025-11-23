"""For his birthday, Jai arranges a celebration. The party has N attendees. These N individuals choose to play building tower game.
X building tiles are available. Each player chooses one tile in a round, which they then all place in the tower.
The game is valid if:
Each round, each player receives a tile, and in the end, every tile is used.
Determine whether the game is playable given N and X."""

n = int(input("Enter the number of attendees: "))
x = int(input("Enter the number of building tiles that are available: "))
print("The game is playable") if (x%n==0) else print("The game is not playable")

