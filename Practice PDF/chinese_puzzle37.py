"""Write a python program to solve a classic ancient Chinese puzzle.
We count 35 heads and 94 legs among the chickens and rabbits in a farm. How many chickens and how many rabbits do we have?
Sample Input            Expected Output
heads-150 legs-400      100 50
heads-3 legs-11         No solution
heads-3 legs-12         0 3
heads-5 legs-10         5 0"""

heads = int(input("heads"))
legs = int(input("legs"))
y = legs/2 - heads
x = 2*heads - legs/2
if x and y:
    print(x,y)
else:
    print("No solution")