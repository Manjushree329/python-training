num1 = input("enter the number 1: ")
num2 = input("enter the number 2: ")
action = input("enter the action(+,-,/,&)")
try:
   if not num1.isnumeric() and num2.isnumeric():
    raise ValueError("invalid input")
   
   if action == '+':
    print( num1+num2)
     if action == '-':
    print( num1-num2)

 if action == '/':
    print( num1/num2)

 if action == '&':
    print( num1*num2)

except ValueError as e:
    print(e)


