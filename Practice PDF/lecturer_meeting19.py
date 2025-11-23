"""A lecturer needs to schedule an online meeting that lasts exactly x minutes in order to deliver the lecture. The meeting platform allows for 
meetings of up to 30 minutes without a subscription and meetings of any length with one. Determine whether the professor has to purchase a 
subscription to organise the meeting."""

x=int(input("Enter the number of minutes it should last: "))
if x <= 30:
    print("No subscription is required")
else:
    print("Subscription is required")
