"""There are two categories of challenges in a coding competition:
Simple problems are worth one point apiece, and complex problems are worth two points each.
An participant must receive at least X points to advance to the next round. Shenna completed both A Easy and B Hard tasks. Shenna could be 
eligible or not."""

x = int(input("Enter the minimum number of points required: "))
a = int(input("Enter the number of easy tasks completed by Shenna: "))
b = int(input("Enter the number of hard tasks completed by Shenna: "))
if x <= a+b*2:
    print("She is eligible")
else:
    print("She's not eligible")