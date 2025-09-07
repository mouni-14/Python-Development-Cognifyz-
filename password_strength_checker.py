#level-2 task-3 : password strength checker

password=input("enter password:")
def strength(password):
    length=len(password)
    upper=False
    lower=False
    digit=False
    special=False
    for i in password:
        if i.isupper():
            upper=True
        elif i.islower():
            lower=True
        elif i.isdigit():
            digit=True
        else:
            special=True

    if length>=8 and upper and lower and digit and special:
        print("strong password")
    elif length>=6 and (upper or lower) and digit:
        print("medium password")
    else:
        print("weak password")
strength(password)

