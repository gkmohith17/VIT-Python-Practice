"""Kiran has decided to drink exactly x litres of tea per day. He is holding an empty jar with a capacity of y litres.
Kiran can go to the tea shop to refill the jar. The jar is completely filled to the top with each refill, and Chef is charged z rupees.
Kiran wonders how much money she should pay to drink exactly X litres of tea every day.
Input: 
3 3 3
6 3 3
5 7 2
9 4 5
Output:
3
6
2
15"""

(x,y,z)=map(int,input().split())
if x%y==0:
    amount=z*(x//y)
else:
    amount=z*((x//y)+1)
print(amount)