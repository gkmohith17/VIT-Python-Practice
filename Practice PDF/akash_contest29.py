"""Akash took part in a contest and received the rank X. Akash is looking for his name in the ranking list, but there are far too many pages. There 
are 25 people on each page. Akash is looking for the exact page number that contains his name.
Assist Akash in locating the page number.
Input
1
34
150
74
Output:
1
2
6
3"""

r = int(input("Enter the rank of Akash: "))
n = r/30
print("Page number:",format(n,'.0f') )