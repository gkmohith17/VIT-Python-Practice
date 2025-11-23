"""With EEG signal, human brain speed is measured in bits per second (bps). An analyst has a threshold limit of X bits per second above which 
their calculations are prone to errors. If the analyst is currently working at Y bits per second, is he prone to errors? If the analyst is prone to 
errors print YES, otherwise print NO."""
x=int(input("Enter the threshold limit in bps"))
y=int(input("Enter the bps he is working on: "))
if x <= y:
    print("Yes")
else:
    print("No")