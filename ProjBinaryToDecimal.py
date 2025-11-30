
num1=int(input("Enter a binary(base 2) number  "))

store=num1
x=0

y=0

while num1!=0:
    y+=(num1%10)*(2**x)
    x+=1
    num1=num1//10

print("The decimal form of",store,"is",y)