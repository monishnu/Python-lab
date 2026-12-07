def check_sign(number):
    if number>0:
        return"positive"
    if number<0:
        return"negative"
    return"zero"
value=int(input("enter an integer"))
print(check_sign(value))