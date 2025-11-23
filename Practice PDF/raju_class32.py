"""Raju wants to raise his Class program rating, which is at X. A person with rating X is typically advised to solve problems with a difficulty 
range of [X,X+200], or tasks with a difficulty of at least X and at most X+200.
You learn that Raju is presently resolving issues with a Y difficulty level.
Does Raju adhere to the advised procedure?
Input:
1300 1500
1201 1402
300 4000
723 805
1330 512
Output:
YES
NO
NO
YES
NO"""


(a,b)=map(int,input().split())
if b<=a+200 or b>a:
    print("YES")
else:
    print("NO")