
#level-1 task-1 : String reversal

a=input("enter a string:")
print("The original string is:",a)
def rev(a):
    b=''.join(reversed(a))
    print("The reversed string is:",b)
rev(a)
