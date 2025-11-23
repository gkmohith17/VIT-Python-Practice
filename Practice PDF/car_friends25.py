"""A single car may hold a maximum of four passengers. N buddies want to host a party at a restaurant. Calculate the minimum needed cars to 
accommodate all the friends. """

n = int(input("Enter the total number of friends: "))
if n%4 <4:    
    print("The minimum number of cars required is:",n/4+1)
else:
    print("The minimun numbers of cars required is: ",n/4)