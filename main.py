print("*******************************")
print("WELCOME TO CALCULATOR")
print("SELECT THE OPERATION YOU WANT TO PERFORM:")
print("note: calculation can be performed between two number taken as a and b")
a=int(input("enter a : your first number>>>"))
b=int(input("enter b: your second number>>>"))
c=None
per=int(input("For MULTIPLICATION enter '1'\n"
          "For ADDITION enter '2'\n"
          "For SUBTRACTION enter '3'\n"
          "For DIVIDATION enter '4'\n"
          "For REMAINDER checking enter '5'\n"))
if(per==1):
    print("you choose MULTIPLICATION")
    c=a*b
elif(per==2):
    print("you choose ADDITION")
    c=a+b
elif(per==3):
    print("you choose SUBTRACTION")
    c=a-b
elif(per==4):
    print("you choose DIVIDATION")
    c=a/b
elif(per==5):
    print("you choose MODULUS")
    c=a%b
else:
    print("enter correct input!!!")





if(c!=None):
    print("******************************")
    print(f"YOUR RESULT IS:\n{c}")
else:
    print("***********ERROR**********")
    print("PLEASE! ENTER CORRECT INPUT!!!!!")
