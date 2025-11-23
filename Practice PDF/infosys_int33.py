"""Infosys: Write a python program to find and display the product of three positive integer values based on the rule mentioned below:
It should display the product of the three values except when one of the integer values is 7. In that case, 7 should not be included in the 
product and the values to its left also should not be included.
If there is only one value to be considered, display that value itself. If no values can be included in the product, display -1.
Note: Assume that if 7 is one of the positive integer values, then it will occur only once. Refer to the sample I/O given below.
Sample Input
Expected Output
1, 5, 3
15
3, 7, 8
8
7, 4, 3
12
1, 5, 7
-1
"""

(a,b,c)=map(int,input().split(", "))
if a != 7  and b!=7 and c!=7:
    print(a*b*c)
elif a == 7  and b!=7 and c!=7:
    print(b*c)
elif a != 7  and b==7 and c!=7:
    print(c)
elif a != 7  and b!=7 and c==7:
    print("-1")