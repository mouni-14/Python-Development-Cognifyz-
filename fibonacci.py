
#level-2 task-4 : fibonacci sequences

a=int(input("enter a number:"))
def fibo(a):
    f0=0
    f1=1
    for i in range(a):
        print(f0,end=" ")
        f2=f0+f1
        f0=f1
        f1=f2
fibo(a)


