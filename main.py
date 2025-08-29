#Write a program to make a calculator : For making a calculator create four functions add, subtract, multiply, divide. Ask for a choice from users which operation they want to perform. Take user input whatever operation they want to perform And call that function accordingly
def add (x,y):
    print(x,"+",y,"=",x+y)
def  substruction(x,y):
    print(x,"-",y,"=",x-y)
def  multiply(x,y):
    print(x,"*",y,"=",x*y)
def  divide(x,y):
    print(x,"%",y,"=",x%y)
print("Enter a operation")
print("a.Add")
print("b.substract")
print("c.multiply")
print("d.divide")
choice=input("Enter a, b ,c, d")
num1=int(input("Enter the first number"))
num2=int(input("Enter the second number"))
if choice=="a":
    add(num1,num2)
elif choice=="b":
    substruction(num1,num2)
elif choice=="c":
    multiply(num1,num2)
else:
    divide(num1,num2)

