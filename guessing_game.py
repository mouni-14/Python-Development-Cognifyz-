#level-2 task-1 : guessing game

import random as r

a=r.randint(1,100)
print(a)
while True:
    b=int(input("Guess random number between 1 to 100: "))
    if b==a:
        print("Congratulations!!! you have correctly guessed the number")
        break
    elif b>a:
        print("your guess is too high")
    else:
        print("your guess is too low")

