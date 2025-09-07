#level-2 task-2 : number guesser

import random as r

start=int(input("enter the start of range:"))
end=int(input("enter the end of range:"))
a=r.randint(start,end)
print(a)
while True:
    b=int(input("Guess random number between {} to {}: ".format(start,end)))
    if b==a:
        print("Congratulations!!! you have correctly guessed the number")
        break
    elif b>a:
        print("your guess is too high")
    else:
        print("your guess is too low")

