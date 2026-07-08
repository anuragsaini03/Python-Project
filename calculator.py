
#operations

def add(x, y):
    return x + y

def sub(x, y):
    return x - y

def multi(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error: Division by Zero"
    return x / y

#take input

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
oper = input("Enter apertion ( +, -, *, /): ")

if oper == '+':
    result = add(num1, num2)
elif oper == '-':
    result = sub(num1, num2)
elif oper == '*':
    result = multi(num1, num2)
elif oper == '/':
    result = divide(num1, num2)
else:
    result = "Invalid Operator"

#output
print(result) 
