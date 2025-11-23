"""Given a list of integer values. Write a python program to check whether it contains the same number in an adjacent position. Display the count 
of such adjacent occurrences
Sample Input                Expected Output
[1,1,5,100,-20,-20,6,0,0]    3
[10,20,30,40,30,20]          0
[1,2,2,3,4,4,4,10]           3"""

a=list(map(int,input().split()))
print(a)
count=0
mem=a
for i in a:
    if mem == i:
        count+=1
    mem=i
print(count)