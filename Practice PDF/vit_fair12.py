"""In VIT, there is a fair going on. Albert wants to go to the fair with his N friends. Albert is able to obtain K fair passes. Will Albert and his N 
friends be able to attend the fair?
A person can only enter the fair with one pass, and each pass can only be used by one person"""

n=int(input("Enter the number of friends: "))
k=int(input("Enter the number of passes: "))
if n+1>=k:
    print("Yes they can attend")
else:
    print("No they cant attend")