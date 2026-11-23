n=int(input("enter the number"))
psum=nsum=zerocount=0 
while(n!=-1):
    
    if(n>0):
        psum+=n
    elif(n<0):
        nsum+=n
    else:
        zerocount+=1    
    n=int(input("enter the number"))
print("sum of positive number:", psum)
print("sum of negtive number:", nsum)
print("number of zero:", zerocount)