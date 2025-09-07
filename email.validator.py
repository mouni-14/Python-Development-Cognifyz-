
#level-1 task-3 : email validator


a=input("enter email:" )
check="@gmail.com"
def valid(a):
    if a.endswith(check):
        print("you have entered valid email")
    else:
        print("you have entered invalid email")
valid(a)

