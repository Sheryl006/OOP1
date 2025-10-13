x = int(input("Enter first value:"))
y = int(input("Enter second value:"))

if  x > y:
    print(x,"is grater than",y)
elif    y > x:
    print(y,"is greater than",x)
elif    x == y:
    print(x,"is equal to",y)
else:
    print("Invalid")