
#level-1 task-4 calculator program


a=int(input("enter first number:"))
b=int(input("enter second number:"))
print("1->Addition \n 2->Subtraction \n 3->Multiplication \n 4->Division \n 5->Modulo \n 6->Exit")
while True:
    choice=input("enter your choice:")
    if choice=='1':
        c=a+b
        print("Addition of 2 numbers is:",c)
    elif choice=='2':
        c=a-b
        print("Subtraction of 2 numbers is:",c)
    elif choice=='3':
        c=a*b
        print("Multiplication of 2 numbers is:",c)
    elif choice=='4':
        c=a/b
        print("Division of 2 numbers is:",c)
    elif choice=='5':
        c=a%b
        print("Modulo of 2 numbers is:",c)
    elif choice=='6':
        print("you have exited")
        exit()
    else:
        print("Invalid choice")

