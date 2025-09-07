#level-1 task-5 : palindrome checker

a=input("enter a string:")
print("The original string is:",a)
def palin(a):
    b=''.join(reversed(a))
    print("The reversed string is:",b)
    if a==b:
        print("The given string is palindrome")
    else:
        print("The given string is not palindrome")
palin(a)

