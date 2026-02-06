#Write a Python program to check whether a number entered by the user is greater than 50 or 
# not. Also, if it is greater than 50, then check whether it is odd or even.
num_user=int(input("Please, enter any desired number"))
if num_user>50:
    print("It is greater than 50!")
    if num_user%2==0:
        print("And it is even!")
    else:
        print("And it is odd")
else:
    print("It is not greater than 50!")
