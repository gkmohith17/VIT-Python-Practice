"""Write a basic python program to validate User Name and Password. In this program, User name and password is assigned by the 
administrator. If the user is entering wrong username or password for 5 times display invalid username or password, display Wrong entry 
and 4 more trial left. Finally in the fifth time print the system is locked due to wrong try for 5 times"""


for i in range(5):
    user_name = input("Enter the username")
    password = input("Enter the password: ")
    if user_name == "gkmohith17" and password == "Password":
        print("Logined")
        break
    else:
        print("Invalid Username or password")
        print(4-i,"more trial left")
        if i==4:
            print("The system is locked due to wrong try for 5 times")