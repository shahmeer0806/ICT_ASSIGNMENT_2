# Defining functions

def add ( a, b):
    return a + b
def subtract ( a, b):
    return a - b
def multiply ( a, b):
    return a * b
def divide (a, b):
    if b != 0:
        return (a)/b
    else:
        print ("ERROR: CAN'T DIVIDE BY ZERO")


# End of function definitions

#Start of main code

x = input("Enter First Number: ")
y = input("Enter Second Number: ")

operation = input ("What operation woul you like to execute? (+, -, *, /): ")

if operation == '+':
    print (f'The result is: {add (float(x), float(y))}')
elif operation == '-':
    print (f'The result is: {subtract (float(x), float(y))}')
elif operation == '*':
    print (f'The result is: {multiply (float(x), float(y))}')
elif operation == '/':
    print (f'The result is: {divide (float (x),float (y))}')
else:
    print ("INVALID INPUT")
