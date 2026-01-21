def addition(a,b):
    print(a+b)
def subtraction(a,b):
    print(a-b)
def multiplication(a,b):
    print(a*b)
def division(a,b):
    print(a//b)

print("1 for addition \n2 for subtraction \n3 for multiplication \n4 for division")
iput=int(input("Enter your number:"))
if(iput==1):
    a=int(input("Enter a Value:"))
    b=int(input("Enter b value:"))
    addition(a,b)
elif(iput==2):
    a=int(input("Enter a Value:"))
    b=int(input("Enter b value:"))
    subtraction(a,b)
elif(iput==3):
    a=int(input("Enter a Value:"))
    b=int(input("Enter b value:"))
    multiplication(a,b)
elif(iput==4):
    a=int(input("Enter a Value:"))
    b=int(input("Enter b value:"))
    division(a,b)
else:
    quit()



