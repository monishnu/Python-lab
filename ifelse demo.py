

a=int(input("enter the number a;"))
b=int(input("enter the number b:"))
c=int(input("enter the number c:"))

if(a>b and a>c):
    print(f"{a} is largest:")

elif(b>a and b>c):
    print(f"{b} is largest:")   

else:
    print(f"{c} is largest:")
