#Enter a string
#0 1 2 3 4 5 6 7 8 9
#
# H E L L O W O R L D

text=input("enter a string")

print("*"*10+"Indexing and slicing"+"*"*10)

print("first character:", text[0])

print("last character:", text[-1])

print("first 3 characters:", text[0:3])

print("from index 3 onwards",text[3:6])

print("reverse of text:",text[::-1])

print("every third character:", text[::3])

print("*"*10+"case conversion"+"*"*10)

print("upper case:", text.upper())

print("lower case:", text.lower())

print("swapcase:", text.swapcase())

print("*"*10+"Count Occurence"+"*"*10)

sub=input("enter character of substring:")

print("'"+sub+"'occurs", text.count(sub), "times(s)")

print("*"*10+"replace word"+"*"*10)

old=input("enter the word to replace:")

new=input("enter the new word:")

print("after replacing:", text.replace(old,new))

print("*"*10+"split and join"+"*"*10)

words=text.split()

print("after splitting:",words)

print("after joining;", "-".join(words))


