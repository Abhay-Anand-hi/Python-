


                        # LPU Btech(cse)2025 INT-108




# 14/08/2025

'''print("hello")
print("Lpu")

a="Hello LPU"
print(a)

b=10
print(b)

c=5
d=12
e=c+d
print(e)
m=c * d
print(m)
print("Multiplication of 2 no's : " , m)

    #Formatted string literal
print(f"Multiplication of 2 no's : {m:.2f}")
                        from curses.ascii import isalpha, isdigit

                        from numpy.f2py.auxfuncs import ischaracter

                        #(.2f -> till the decimal points needed)'''
                        #import re

                        #from jupyter_core.version import pattern

                        #from charset_normalizer.cd import characters_popularity_compare

                        # Errors
#Syntax error
'''print(Hello)'''    #(There is no "" that's why it creates syntax error)
#Runtime Error
'''a=10
b=0
c=a/b
print(c)''' #(here its a zero division error as a no cannot be divided by a zero)

#Ex- Sum of a & b
#(pre entered)
'''a=10
b=5
c=a+b
print(c)
print("Sum of a & b : " , c)'''

#(user input)
'''a=int(input("Enter a number: "))
b=int(input("Enter b number: "))
c=a+b
print("Sum of a & b : " , c)'''

#types of input
'''a=str(input("Enter string number: "))    # string
b=int(input("Enter integer number: "))    # integer
c=float(input("Enter float number: "))  # float
d=input("Enter anything: ")         # normal
print(a,b,c,d)'''




# 20/08/2025

# print in different ways
'''a1 = "Where there is a will , there is a way "
print(a1)
print("Where there is a will , there is a way")
print("Where","there","is","a","will,","there","is","a","way")
print("Where","there","is","a","will," , end='')
print("there","is","a","way")'''




# 21/08/2005

# Comments
# (# hashtag) used for making one-line comment
# (''' ''' docstring) used for making multi-line comments
#print("This is my first python class")     {single line comment by hashtag # }
'''print("Welcome to lpu")
print("have a great day")       {Multi line comment by ''' '''}
print("Hello Hello")
print("hello world")'''        # can be used after the line of code , aka in line comment

'''import keyword
a=keyword.kwlist
print(a)
print("--------------------------------------------")
print("Tota number of keyword present is :- " , len(a))        # len() = used to find the length
print(keyword.iskeyword('for'))
print(keyword.iskeyword('else'))
print(keyword.iskeyword('Else'))    # E - e  , it is case-sensitive
print(keyword.iskeyword('lambda'))
print(keyword.iskeyword('import'))
print(keyword.iskeyword('Import'))'''      # case-sensitive

'''length = 19
snake = "King cobra"
print(snake , " Can grow up to length of " , length , "feet")
length1 = input("enter the length of snake")
snake1 = input("enter the name of snake")
print(snake1 , " can grow up to length of " , length1 , "feet")'''

# literals
'''a_1 = 5
print(a_1)

this_is_python_class=" welcome here "
print(this_is_python_class)

1_a=1       # invalid literal
print(1_a)

@as=1
print(@as)     # invalid syntax

_hi= 1      # "_" allowed
print(_hi)

side_1=10
side_2=20
result=side_1*side_2
print(result)

kilometers = int(input("Enter the kilometers to convert into miles : - "))
convertfactor = 0.621371
miles = kilometers * convertfactor
print(miles , "miles")

str_1 = " welcome "
print(str_1*10)

print("welcome" + "lpu")

name = input("Enter your name:- ")  
print(" My name is " + name)
print(" My name is " , name)'''




# 22/08/2025

#chained assignment
'''value1=value2=value3="Hello"
print(value1)
print(value2)
print(value3)

value1=99
value2="hello Python"
value3="Hello World"
print(value1)
print(value2)
print(value3)'''




# 27/08/2025'

# q1 ;
'''p=2.34
q=2.34
print(p)
print(q)
p = 10
r = 0.66
print(p+q+r)'''

# q2 ;
'''a = b = c = "Python"
print(a)
print(b)
print(c)
a = 100
b = c = 200
print(a+b+c)'''

#q3 ;
'''x = "Hello"
y = "World"
print(x)
print(y)
print(x+y)'''      # "+" is use to concatenate string values

#q4
'''s = "Python"
print(s)
t = "String"
t*=2
print(s+t)'''

#q5
'''a = "data"
print(a)
b = "science"
b*=3
print(a+b)'''

#q6
'''x="Hello"
print(x)
y = "world"
print(x, " " , y)'''




# 28/08/2025

#Datatypes ~ number (int.float,complex) , string , list , set , tuple , Dictionary)

'''a = 321
print(type(a))              #type() - is used to find out the data type of the element
a=98.34
print(type(a))
a="Hello World"
print(type(a))
b=23+2j
print(type(b))
r=2
k=4j
print(type(r))'''

#indexing - to find the location of the text like a[(0 to n-1 , or -1 to the n)]

'''a="welcome"
print(a[0],a[-7])'''

#list
'''list1=[]        #Empty list
print(list1)
list1=[12,23.5,"hello"]             # multiple data types
print(list1)
li=["Studentname" , 1257489 , 6.8 ]
print(li)'''

#indexing in list
'''li=["Studentname" , 1257489 , 6.8 ]
print(li[:])        # [:] - here colon means all the elements present there
print(li[1])'''

#changing values in list
'''list1=["apple","guava","mango","apple","mango"]
list1[0]="orange"       #[0] - here 0 means the index where to change and by what
print(list1)
list1.append("papaya")      #append - to add only 1 element at the end of the list
print(list1)
l1=list1.append("grapes")   # here l1=list1.append("grapes") apply the changes to the actual list but if we print l1 it will return none
print(list1)            # after the change it will return the changed value print(list1)'''




# 29/08/2025

#list
'''list1=[]
print(type(list1))
set1={}
print(type(set1))
set1=set()
print(type(set1))
set1={133,2,3,4,3,1,2,5,6,7}
print(set1)
set1.add(11)
print(sorted(set1))'''

# question1
'''a=2+3j
b=3+4j
print(a-b)

#question2
a="dreamtogoogle"
print(a[0])
print(a[1])
print(a[2])
print(a[3])
print(a[-3])
print(a[-2])
print(a[-1])
print(a[:4])
print(a[-3:])
print(*a[:4] , sep="\n")        # we can seperate words by using print(* a[:], sep="\n")
print(*a[-3:] , sep="\n")       # to print without loop'''

#question3
'''b=['a','b','c','d','e','f','j','m','i','h','g']
print(*b[:5] , sep="\n")
print(*b[-2:] , sep="\n")

#question4
a=2+3j
b=3+4j
print(a*b)'''

# tuple
'''mytuple=(1,)
print(mytuple)
print(type(mytuple))

mytuple2=("monday","tuesday","wednesday","thursday","friday","saturday","sunday")
print(mytuple2)
print(type(mytuple2))
print(mytuple2[0])
print(*mytuple2[1:5],sep="\n")'''




#10/09/2025


#eval() function which consider string
# inside the func as an expression
'''a=int(input("Enter a: "))
b=int(input("Enter b: "))
e=eval("a+b")   #a+b will be an exp , not string
print(e)
print(eval("a*b"))
print(eval("a//b"))
print(eval("a**b"))'''



#11/09/2025


#string modulo operator
#in canse of string
'''name="Ravi"
print("Good morning , %s! " % (name))       # here %s replaces the name sting that is inputed , and we have to end with %(the variable)

#formatted output with integer and string also
a=int(input("Enter value of a: "))
b=int(input("Enter value of b: "))
str=input("Enter value of str: ")
print("a = %d , b = %d , string= %s" % (a,b,str))
print("a= {} , b={} , string = {}".format(a,b,str))     # use of format tag
#'a' should print at index 0 , b at 1 , str at 2
print("a= {0} , b={1} , string = {2}".format(a,b,str))
print("a= {1} , b={0} , string = {2}".format(a,b,str))'''      # after changing a & b index/values

#bitwise operator

# id() function to check identity of the object




#12/09/2025

#17/09/2025

#for loop
'''str1="python"
for i in str1:
    print(i)
    print(i,end=" ")
    print(i,end="&")'''

'''lst1=["apple","mango","papaya"]
for i in lst1:
    print(i)
    print(i,end=" ")
    print(i,end="&")'''

'''d1={"name":"ABC","Dept":"CSE","age":30}
for i in d1:
    print(i)
    print(d1[i])
    print(i,d1[i])'''



#18/09/2025

#range()

'''for i in range(6):
    print(i)'''

'''for i in range(1,10):
    print(i)'''

'''for i in range(2,10,2):
    print(i)'''

'''for i in range(10,0,-1):
    print(i)'''

#print 1-n (both inclusive)
'''n=int(input("Enter a number: "))
for i in range(1,n+1):
    print(i)'''

#factorial of number
'''fact=1  #for factorial we need to have a variable with a constant value
num=int(input("Enter a number: "))
for i in range(1,num+1):
    fact*=i
    print(fact)'''


#for loop
'''n=int(input("Enter a number: "))
a=0
b=1
for i in range(n):
    print(a , end=" ")
    x=a
    a=b
    b=x+b'''



#19/09/2025

#reverse number from while loop
'''a=int(input("Enter a number: "))
rev=0
while a>0:
    digit=a%10
    rev=rev*10+digit
    a=a//10
print(rev)'''

#palindrome
'''a=int(input("Enter a number: "))
rev=0
orignal=a
while a>0:
    digit=a%10
    rev=rev*10+digit
    a=a//10
if a==orignal:
    print("yes palindrome")
else:
    print("no not a palindrome")'''

#class question to find a string from a character and print till it
'''a=str(input())
b=str(input())
for i in a:
    print(i,end=" ")
    if i==b:
        break'''

#class question , to find vowel and print he string
'''a=input()
b=["a","e","i","o","u","A","E","I","O","U"]
for i in a:
    print(i,end=" ")
    if i in b:
        break'''




#24/09/2025

#question1
'''n=int(input("Enter a number: "))
x=int(input("Enter a number: "))
sum1=0
count=1
while count<=n:
    if count%2==0:
        sum1=sum1+count*x
    count=count+1
print(sum1)'''

#fibonacci series
'''n=int(input("Enter a number: "))
if n>=1:
    print("0")
if n>=2:
    print("1")
a=0
b=1
count=2
while count<n:
    series=a+b
    print(series,end=" ")
    a=b
    b=series
    count+=1'''

#question2
'''a=input("Enter a number: ")
for i in a:
    print(i)
    print(i,end=",")'''

#question3
'''a=input()
b=0
for i in a:
    b=b+1
print(b)'''

#question4 factors
'''a=int(input("Enter a number: "))
for i in range(1,a+1):
    if a%i==0:
        print(i,end=" ")'''

#question5
'''a=int(input("Enter a number: "))
sum=0
for i in range(1,a+1):
    if a%i==0:
        sum=sum+i
if sum==a:
    print("yes perfect number")
else:
    print("Not a  perfect number")'''

#question6 (add n with n for n times)
'''n=int(input("Enter a number: "))
sum1=0
for _ in range(n):
    sum1=sum1+n
print(sum1)
print(n^n)'''

#question7  (perfect sqrt of a number then break)
'''a=int(input("Enter a number: "))
b=int(input("Enter a number: "))
for num in range(a,b+1):
    print(num,end=" ")
    i=1
    prft_sq=0
    while i*i<=num:
        if i*i==num:
            prft_sq=1
            break
         i+=1
    if prft_sq and num%2!=0:
        break'''

#to print *,** , *** in pattern
#1st way
'''a=int(input("Enter a number: "))
for i in range(1,a+1):
    print(" * " * i )
#2nd way
a=int(input("Enter a number: "))
for i in range(1,a+1):
    for j in range(1,i+1):
        print(" * " , end=" ")
    print()

# to print 1, 12,1234
a=int(input("Enter a number: "))
for i in range(1,a+1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()'''

#find the character in the sentence
'''a=input("Enter a sentence: ")
b=input("Enter a string: ")
for i in a:
    print(i,end=" ")
    if i == b:
        break'''

#taking 2 input then finding if the starting and ending is divisible by 10 is yes break
'''a=int(input("Enter a number: "))
b=int(input("Enter a number: "))
for i in range(a,b+1):
    print(i,end=" ")
    if i%10==0:
        break'''

#take a word and break if found a vowel
'''a=str(input("Enter a sentence: "))
for i in a:
    print(i,end=" ")
    if i in "aeiouAEIOU":
        break'''

#if-else

#print if divisible by 2 and 3 both
'''a=int(input("Num 1 : "))
b=int(input("Num 2: "))
c=int(input("Num 3: "))
d=int(input("Num 4: "))
if a%2==0 and a%3==0:
    print(a)
if b%2==0 and b%3==0:
    print(b)
if c%2==0 and c%3==0:
    print(c)
if d%2==0 and d%3==0:
    print(d)'''

#find if the last number is even and if yes then repace with e
'''a=input("Enter a 4 digit number: ")
if int(a[-1])%2==0:
    print(a[:-1]+"e")
else:
    print(a)'''

#max or min
'''a=int(input("Num1: "))
b=int(input("Num2: "))
if a==b:
    print("print unique numbers")
else:
    if a>b:
        print("Maximum")
    else:
        print("Minimum")'''

#second smallest number
'''a=input("Enter a number1: ")
b=input("Enter a number2: ")
c=input("Enter a number3: ")
d=[a,b,c]
d.sort()
print(d[1])
#2nd way
a=input("Enter a number: ")
b=input("Enter a number: ")
c=input("Enter a number: ")
if (a>b and a<c) or (a<b and a>c):
    print(a)
elif (b>a and b<c) or (b<a and b>c):
    print(b)
else:
    print(c)'''

#positive , negative , non
'''a=int(input("Enter a number: "))
if a>0:
    print("Positive number")
elif a<0:
    print("Negative number")
else:
    print("Zero")'''

#equality check
'''a=int(input("Enter a number: "))
b=int(input("Enter a number: "))
if a==b:
    print("Both are equal")
else:
    print("Both are not equal")'''

#string
#string manipulation
'''a=str(input("Enter a string of length 6:-"))
if len(a)==6:
    if (a[:2] != a[-2:]):
        print(a[:2]+a[-2:])
    else:
        print(a[2]+a[3])
else:
    print("Enter a string of length 6")'''

#circle area circumference
'''radius=float(input("Enter a number: "))
pi=3.14
if radius < 15:
    print(f"{pi*radius**2:.2f}")
else:
    print(f"{pi*radius*2:.2f}")'''

#quadrilateral
'''a=int(input("Enter side1: "))
b=int(input("Enter side2: "))
c=int(input("Enter side3: "))
d=int(input("Enter side4: "))
if a<0 or b<0 or c<0 or d<0:
    print("Not possible")
else:
    list=[a,b,c,d]
    list.sort()
    if list[1]==list[2] or list[1]==list[3] or list[2]==list[3]:
        print("yes possible")
    else:
        print("no")'''

#digit sum
'''a=int(input("Enter a 2 digit number: "))
b=a%10
c=a//10
sum=b+c
if sum<10:
    print(a)
else:
    print("Invalid number")'''



#26/09/2025

#string manipulation similatrity check
'''a=str(input("Enter a string: ")).lower()
if len(a)==6:
    if (a[:2] == a[-2:]):
        print(a[:2] + a[-2:])
    else:
        print(a[2] + a[3])
else:
    print("Enter a string of length 6")'''

# square area or peremeter
'''s=float(input("Enter the sides of the square: "))
if s<10:
    print(f"{s*s:.2f}")
else:
    print(f"{4*s:.2f}")'''

# products of square of digits
'''a=input("Enter a 2 digit number: ")
b=input("Enter a 2 digit number: ")
if len(a) and len(b) ==2:
    c=int(a[0])**int(a[0])*int(a[1])**int(a[1])
    d=int(b[0])**int(b[0])*int(b[1])**int(b[1])
    diff=c-d
    if diff<0:
        print("N")
    elif diff>0:
        print("P")
    else:
        print("z")
else:
    print("Enter a string of length 2")'''

#days in a month
'''n=int(input("Input : "))
if n == 1 or n==3 or n==5 or n== 7 or n==8 or n==10 or n==12:
    print("31 days")
elif n==2:
    print("28 or 29 days depends on the leap year")
else:
    print("30 days")'''

#power and substract
'''n=int(input("Input n : "))
k=int(input("Input k : "))
a=n**k
b=n+k
c=a-b
if c < 10:
    print("Good")
elif c == 10:
    print("Better")
else:
    print("Best")'''

#last character type
'''a=input("Enter a string: ")
if a[-1].isalpha():
    print("Alphabet found")
elif a[-1].isdigit():
    print("Number found")
else:
    print("Character found")'''

#arithemetic operation
'''a=int(input("Enter a number: "))
b=int(input("Enter a number: "))
c=input("Enter the arithemetic operation symbol:- ")
d=["+", "-", "*","/","//","%","**"]
if c in d:
    if c == "+":
        print(a+b)
    elif c == "-":
        print(a-b)
    elif c == "*":
        print(a*b)
    elif c == "/":
        print(a/b)
    elif c == "//":
        print(a//b)
    elif c == "%":
        print(a%b)
    else:
        print(a**b)
else:
    print("Invalid operator")'''

#first character tyoe
'''a=str(input("Enter a string: "))
if a[0].isalpha():
    print("Alphabet found")
elif a[0].isdigit():
    print("Number found")
else:
    print("Character found")'''

#Comparision operator
'''a=int(input("Enter a number: "))
b=int(input("Enter a number: "))
c=input("Enter the Comparison operation symbol:- ")
d=["==","!=",">",">=","<","<="]
if c in d:
    if c=="==":
        print(a == b)
    elif c=="!=":
        print(a != b)
    elif c==">":
        print(a > b)
    elif c=="<":
        print(a < b)
    elif c=="<=":
        print(a <= b)
    elif c==">=":
        print(a >= b)
else:
    print("Invalid comparison operator")'''

#rev of ****,***,**,*
'''a=int(input("Enter a number: "))
for i in range(a,0,-1):
    print(" * " * i )
#2nd way
n=int(input("Enter a number: "))
for i in range(n,0,-1):
    for j in range(i):
        print(" * " , end=" ")
    print()'''

#rev for 12345,1234,123,12,1
'''a=int(input("Enter a number: "))
for i in range(a+1,0,-1):
    for j in range(1, i+1):
        print(j,end=" ")
    print()'''

#to print square made of *
'''a=int(input("Enter a number: "))
for i in range(a):
    for j in range(a):
        if i == 0 or i == a-1 or j == 0 or j == a-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()'''


#armstrong number ~ means taking the length of the number and raise the power as the length of the number and ,
#add all the raised power then check if the number obtained is equal to the given number or not.
'''a=int(input("Enter a number: "))
sum = 0
b = len(str(a))
for i in str(a):
    sum += int(i) ** b

if a == sum:
    print("Armstrong number")
else:
    print("Not an armstrong number")

#2nd way of armstrong number
a=int(input("Enter a number: "))
b=len(str(a))
sum=0
temp=a
while temp > 0:
    d= temp % 10    # last digit
    sum += d ** b   
    temp //= 10     # first digit
if a == sum:
    print("Armstrong number")
else:
    print("Not an armstrong number")'''




#01/10/2025

#Functions

#parameter - /we have to use parameter when we want to hold a value temporary / aka local holder
'''def greet(name,age):
    print("Hello " + name + "! You are " + str(age) + " years old.")
greet("Alice",24)'''
#Example1
'''def greet(name,age):
    print("Hello " + name + "! You are " + str(age) + " years old.")
name= input("Enter your name: ")
age = int(input("Enter your age: "))
greet(name,age)'''
#Example 2
'''def greet(name,age):
    print("Hello " + name + "! You are " + str(age) + " years old.")
greet("Alice",24)
greet("Bob",26)'''

#augumeter - used when we are calling a function
'''def greet(name,age):
    print("Hello " + name + "! You are " + str(age) + " years old.")
greet("Alice",24)'''
#Example
'''def greet(name,age):
    print("Hello " + name + "! You are " + str(age) + " years old.")
name= input("Enter your name: ")
age = int(input("Enter your age: "))
greet(name,age)'''

# diff btwn print and return
'''def add(a,b):
    print(a+b)
    return a+b
res=add(10,2)
print(res)'''



#08/10/2025

#Positional arguments ~ just the position of the argument matters
'''def greet(name,age):
    print(f"Your name is {name}, and you are {age} years old.")
n=input("Enter a name: ")               #calling section of positional argument
age=int(input("Enter your age: "))
greet(n,age)'''

#Keyword arguments ~ we have to asign using "=" operator to perticular variable
'''def students(name,age,course):
    print(f"Your name is {name}")
    print(f"Your age is {age}")
    print(f"Your course is {course}")
students(name="Me",age=24,course="CSE")       #Calling section of keyword argument
students(course="BTECH(CSE)",age=19,name="Me..!!")
students("Shree",21,"INT")   #From positional argument , if we use def students(*,name,age,course):
                                                                        #then we cant use this 
n=input("Enter a name: ")                      #User input calling section ~ we have to declare the variables taken 
a=int(input("Enter a age: "))
c=int(input("Enter a course: "))
students(age=a,course=c,name=n)'''

#default function
'''def greet(name="Guest"):
    print("Hello " + name + "!")
n=input("Enter a name: ")
greet()
greet(n)
greet("Alice")'''

#arbitrary/variable length argument
'''def add1(* args):       # * uses the amount of number passed through it or the arguments
    sum=0
    for i in args:
        sum += i
    print(sum)
add1(1,2,3,4,5,6)'''




#09/10/2025
#code
'''def mysum(*args):
    sum=0
    for i in args:
        sum += i
    return sum
a=int(input("Enter a number: "))
b=int(input("Enter a number: "))
c=int(input("Enter a number: "))
d=int(input("Enter a number: "))
print(mysum(a,b,c,d))
print(mysum(a,b,c))
print(mysum(a,b))'''

#lambda function ~ unknown function
#regular func ,
'''def square1(x):
    return x*x
n=int(input("Enter a number: "))
print(square1(n))'''
#lambda function
'''n=int(input("Enter a number: "))
sq = lambda x:x*x
print(sq(n))'''
#map function ~ map( function,what is iterating/iterator~list/tuple)
'''list1=[1,2,3,4,5]
a=map(lambda x: x**2,list1)
print(a)'''

#user entered list
'''list1=list(map(int,input().split(",")))      # it converts the input into int & splits the element
print(list(map(lambda x: x+1,list1)))'''

#filter function
'''l1=list(map(int,input().split(',')))
print(list(filter(lambda x:x%2==0,l1)))
#2 argument runs in 1 line
x=10
y=20
add2=lambda a,b : a+b
print(add2(x,y))'''

#filter function with membership operator
'''l1=list(map(int,input().split(',')))
l2=list(map(int,input().split(',')))
a=list(filter(lambda x: x in l1,l2))
print(list(set(a)))'''



#24/10/2025
#list
'''print(all(["9"," "," ","1"]))   #all() ~  checks if all the values are correctly given
print(any([" "," "]))           #any() ~  if any of the element is correct
print(list(enumerate(["a","e","i","o","u"])))   #enumerate() ~ convert into the keys and values
list1 = [1,2,3,4,5,2,1,99,77,55,88,66]
print(len(list1))
print(sorted(list1))
print(min(list1))
print(max(list1))
li=["a","b","c","d","a","a","b"]
print(li.count("a"))
list1.sort()
print(list1)
list1.reverse()
print(list1)
list2=list1.copy()
print(list2)'''

#tuple
''''a=input().split()
b=tuple(map(int,a))
print(b)
print(b[0])
print(b[-1])
print(list(b))'''
'''c=(1,2,3,6,[7,3,2])
c[4][0]=65
print(c)
c[4][2]=21
print(c)'''




#29/10/2025
'''t1=("Python","AI","ML")
v1,v2,v3=t1
print(v1)
x,y=20,40
(x,y)=(y,x)'''




#30/10/2025
#dictionary
'''list1=[1,2,3,4,5]
list2=["red","navy","green","blue","pink"]
z = zip(list1,list2)
print(z)

d1={"red":1," ":2 , "":5 , "green":6}
print(all(d1))      # if all the keys are approved
print(any(d1))      # if any of them are approved
print(len(d1))      # give the no op pairs present
print(d1.items())   # gives the info of all items present
print(d1.keys())    # list of keys
print(d1.values())  # list of values

t2=("one","two","three","four")
d1 = dict.fromkeys(t2)
print(d1)

print(d1.get("red"))    # get() ~ gives the key value of the imput
a1 = d1.setdefault("blue",65)
print(a1)

d1.clear()
print(d1)

d2={"java":32,"cplus":43}
d1.update(d2)
print(d1)'''

# Sets()

'''set1={1,2,3,5,3,3,5,3,1,2,44,33}
print(set1)
print(tuple(set1))
print(list(set1))
a=input("Enter elements:- ")
print(set(a))
emptyset=set()
print(emptyset)'''

#Frozen set is we make on frozen set then it becomes immutable , can be deleted




#06/11/2025

#max3
'''def max_three(a,b,c):
    if a >= b and a>= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c
x = int(input("a: "))
y = int(input("b: "))
z = int(input("c: "))
print(max_three(x,y,z))'''

#greater
'''def greater(a,b):
    return a >= b
def smaller(a,b):
    return a <= b
def notequal(a,b):
    return a != b
x = int(input("a: "))
y = int(input("b: "))
print(greater(x,y))
print(smaller(x,y))
print(notequal(x,y))'''

#Bitwise And
'''def BitwiseAnd(a,b):
    return a & b
def BitwiseOr(a,b):
    return a | b
def BitwiseXor(a,b):
    return a ^ b
x = int(input("a: "))
y = int(input("b: "))
print(BitwiseAnd(x,y))
print(BitwiseOr(x,y))
print(BitwiseXor(x,y))'''

#reverse
'''def reverse(n):
    rev = 0
    while n > 0:
        rev = rev * 10 + n % 10
        n //= 10
    return rev
num = int(input("n: "))
print(reverse(num))'''

#square with star
'''def square(n):
    for i in range(n):
        if i == 0 or i == n-1:
            print("* " * n)
        else:
            print("*" + "  " * (n-2) + " *")
num = int(input("n: "))
square(num)'''


'''def place_value(str1, ind):
    if ind <= 0 or ind >= len(str1):
        return "Index out of range"
    else:
        return str1[ind - 1]
str1 = input()
ind = int(input())
print(place_value(str1, ind))'''




#12/11/2025
#oops

'''class Greet:
    def say_hello(self):
        print("Hello, world!")
g1 = Greet()
g1.say_hello()

class Student:
    def display_details(self):
        print(f"Name:{self.name},Age:{self.age}")
s1=Student()
s1.name = ("AbC")
s1.age = 21
s1.display_details()'''

'''class Student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display_details(self):
        print(f"Name:{self.name},Age:{self.age}")
name=input("Enter your name: ")
age=int(input("Enter your age: "))
#created object
a=Student(name,age)
#calling the function
a.display_details()'''

#what is function , what is anonymus function , for loop while loop , class , how to make opject of class, membership operator , how to create dictionary , format of dictionary ,difference btwn list string dict and tuple , augumented or chained assignment , reverse a string , function , recursion , what is lambda , diff btwn argument / parameter , oops concept ,  object is a oop concept , binding of data and function ,



#14/11/2025


'''class Student:
    def __init__(self,name,roll_number,grade):
        self.name=name
        self.roll_number=roll_number
        self.grade=grade

name=input("Enter your name: ")
roll_number=int(input("Enter your roll number: "))
grade=input("Enter your grade: ")
s1=Student(name,roll_number,grade)
print(s1.name)'''

#instance
'''class Manager:
    def __init__(self,name,department,salary):
        self.name=name
        self.department=department
        self.salary=salary

name=input("Enter your name: ")
department=input("Enter your department: ")
salary=int(input("Enter your salary: "))
manager_1=Manager(name,department,salary)
print(manager_1.name)
print(manager_1.department)
print(manager_1.salary)

class Manager:      #empty class = pass keyword
    pass
manager_1=Manager    #create object
manager_1.name=input("Enter your name: ")       #input from user
manager_1.department=input("Enter your department: ")
manager_1.salary=int(input("Enter your salary: "))
print("Emp name : ",manager_1.name)
print("Emp department : ",manager_1.department)
print("Emp salary : ",manager_1.salary)'''

'''class Student:
    def __init__(self,name,grade):
        self.name=name
        self.grade=grade

    def display_details(self):
        print(f"Name:{self.name},Grade:{self.grade}")
        print("Name: ",s1.name)
        print("Grade: ",s1.grade)

name=input("Enter your name: ")
grade=int(input("Enter your grade: "))
s1=Student(name,grade)
s1.display_details()'''

'''class Car:
    def __init__(self,brand,color):
        self.brand=brand
        self.color=color

    def show_details(self):
        print(f"Brand:{self.brand}, Color:{self.color}")

b1=input("Enter brand: ")
c1=input("Enter color: ")
b2=input("Enter brand: ")
c2=input("Enter color: ")
car1=Car(b1,c1)
car2=Car(b2,c2)
car1.show_details()
car2.show_details()'''


'''class Car:
    def __init__(self,brand,color):
        self.brand=brand
        self.color=color

    def repaint(self,new_color):
        self.color=new_color
        print(f"Brand : {self.brand} repainted to color : {self.color}")

brand=input("Enter brand: ")
color=input("Enter color: ")
car1=Car(brand,color)
new_color=input("Enter new color: ")

print(f"Brand: {car1.brand} has old  Color : {car1.color}")
car1.repaint(new_color)'''



#19/11/2025

# Inheritance
'''class vehicle:
    def start(self):
        print("Starting")
    def stop(self):
        print("Stopping")
class car(vehicle):
    def color(self):
        print("Colored")
c1=car()
c1.color()
c1.start()
c1.stop()'''
#superclass in inherit




#20/11/2025
#data handling oop
# data hiding

'''class car:
    def __init__(self,model):
        self.__model=model
    def __displaydetails(self):
        print(self.__model)
    def show(self):
        self.__displaydetails()
car = car("toyota")
car.show()'''



#21/11/2025
#abstract method
'''from abc import ABC,abstractmethod
class Student(ABC):
    @abstractmethod
    def showdetails(self):
        pass
class Details(Student):
    def showdetails(self):
        print("Student details")
class project(Details):
    def showdetails(self):
        print("Project details")
a=project()
b=Details()
a.showdetails()
b.showdetails() '''

'''from abc import ABC,abstractmethod
import time
class Application(ABC):
    @abstractmethod
    def turn_on(self):
        pass
    def turn_off(self):
        pass
class WashingMachine(Application):
    def turn_on(self,time):
        print(f"washing machine started on {a}s")
    def turn_off(self,time):
        print(f"washing machine stopped on {b}s")

x=WashingMachine()
a=int(input("Enter time to start:- "))
b=int(input("Enter time to stop:- "))
x.turn_on(a)
x.turn_off(b)'''




#27/11/2025
#File handling

#Open files :- r,w,a,r+,w+,a+,rb+,ab+,x, r=read,w=write"it overwrites the value",append , x=gives error is the file not present
#tell-tells the cursor position , seek-change the cursor position then read
#read()-reads in one go the whole code,readline()- read only one full line and breaks if 2nd line came,readlines()-print the words in a list


'''file = open("hello.txt","w")
file.write("Hello world , its my fresh start in python file handling")
file.close()
file=open("hello.txt","r")
print(file.read())
file.close()
file=open("hello.txt","r")
file.seek(8)
print(file.read(8))
file.close()
file=open("hello.txt","w")
file.write("Computer engineering")
file.close()
file=open("hello.txt","r")
print(file.read())
file.close()
file=open("hello.txt","a")
file.write("\nSection K25Ap")
file.close()
file=open("hello.txt","r")
#print(file.read())
#print(file.readline())
#print(file.readlines())
#print(file.tell())
file.close()

'''

#04/12/2025
#meta character and what they

#  .  - matches any single characters without newline
#^ - start of str
#$ - end of str
#% - matches 0 or 1 more occurrence
#+ - matches 1 or more occurrence
#? - 0 or 1 occurence (greedy by dafault)

# \ d - matches digit 0-9
# \ D - matches non digit
# \ w - matches words (A-Z,a-z,_(underscores)
# \ W - matches nonwords
# \ b - word boundary
# \ s - matches whitespace(space,tab,newline)
# \ S - matches non whitespace
#RE(regular expressions) functions
#findall() , search(),match(),split(),sub(),matchall()

'''import re
text="Hello Python !! 123_43"
result=re.findall(r"\d",text)
print(result,len(result))
result1=re.findall(r"\d+",text)
print(result1,len(result1))
r1=re.findall(r"\D+",text)
print(r1,len(r1))
r2=re.findall(r"\s",text)
print(r2,len(r2))
r3=re.findall(r"\S+",text)
print(r3,len(r3))
r4=re.findall(r"\w",text)
print(r4,len(r4))
r5=re.findall(r"\w+",text)
print(r5,len(r5))
r6=re.findall(r"\W",text)
print(r6,len(r6))
r7=re.findall(r"\W+",text)
print(r7,len(r7))
#extract date
t1="today is 04/12/2025"
pattern=r"\d{2}/\d{2}/\d{4}"
print(re.findall(pattern,t1))
p3=r"\d{4}"
print(re.findall(p3,t1))
#extract phone number
t2="Helpine numbers : 91-987654321,92-9888776543"
p2=r"\d{2}-\d{10}"
print(re.findall(p2,t2))

str="Bye2025 Welcome2026"
rr=re.sub(r"\d","*",str)    #sub()=substitute and replace sub(with,what,who)
print(rr)

str1="cat hat rat bat 12334"
s=re.split(r"\s",str1)    #split()-split it into list with split(patern,what)
print(s)
pattern1=r"\b\w{3}\b"
print(re.findall(pattern1,str1))

str2="Hello World"
rr1=re.match("Hello",str2)    #match()-only matches the first word
print(rr1.group())
rr2=re.fullmatch(r"Hello World",str2)
print(rr2.group())
rr3=re.search("Hello",str2)    #search()-search all the patterns
print(rr3.group())'''