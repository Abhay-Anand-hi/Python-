             # The Calculator

def calculator():

    num1=int(input("Enter the first number"))
    num2=int(input("Enter the second number"))
    nm=int(input("Type 1 ~ Addition , Type 2 ~ Subtraction ,  Type 3 ~ Multiplication  , Type 4 ~ Division ,  Type 5 ~ Exponentiation :- "))
    if nm==1:
        a = num1 + num2
        print(a)

    elif nm == 2 :
        b = num1 - num2
        print(b)

    elif nm == 3 :
        c = num1 * num2
        print(c)

    elif nm == 4 :
        d = num1 // num2
        print(d)

    elif nm == 5 :
        e = num1 ** num2

        print(e) 

calculator()