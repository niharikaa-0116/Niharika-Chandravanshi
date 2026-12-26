#comments
#single line cmnt
""" multiline cmment / doc string cmnts"""
# #this is a function to print something
# # """hduehcudhcue
# # ejicifjc
# # jdeckmdjnc"""
# #cntrl + ? se all thing ko comment out kr skte

# print("hello")

# pen = 12
# #3 rules of writing a variable

# #1} you cannot use spaces
# emp pne = 13
# empone = 13

# #2} you cannot start a variable with numeric value
# 1empone =12
# empone1 =12

# #3} you should not use special characters(!@#$%^&*_) in ur variables
# #you can only use (_)
# emp_1 = 12

# #there are three ways of showing spaces
# #1} pascal case
# NumberOne = 1

# #2} camel case
# numberOne = 1

# #3} snake case
# number_one = 1

# #data types
# #inside variable we store data types

# #1st number
# #1. integer [int]
# #2.float (decimal number or p/q)
# #every p by q format is float 
# #3.complex (equations)
# #for complex type we use j symbol

# #2nd string ("")('')
# #you can write anything in double cod or single ("")('')is become a string

# a ="euyd3879jwhd" 
# name = 'he said "hoe are you" '

# #string deepdive 
# age = 14

# paragraph = "hello my name is aishhhh"

# #indexing in string [0 ,1,2,3,4,5,,6]
# #square bracket use for index
# #backward index starting with [-1,-2 ,-3]
# a = "BATTERY"
# print (a[0])
# a = "how are you"
# #for a world we use SSS [start:stop:steps] its called slicing
# #for stop we choose n=1 

# #3rd boolean
# value = True
# value2 = False
#only capital T and F otherwise error


#type casting and type conversion
age = 21

#1) int()
#2) str()
#3) float()
#4) bool()

#in str we convert anything

#false values
# 1) 0
# 2) 0.0
# 3) False
# 4) ""
# 5) []
# 6) ()
# 7) {}
# 8) None
# 
#  #input and output
age = 24
name = "aish"
#1st way of using variables inside a staement
print("hello",name,"your age is",age)

#2nd way we can use a formatted string
print(f"hello {name} your age is {age}")

#inputs (keywords)

# input("what is your age ? :-")

# print(f"how are you your age is {age}")

#1 keywords /predefined functions
#predefined function ko variable nhi bna skte
#for
#print

#2 user defined functions

#age = int(input("what is ur age ? :- "))

a = 10
b = 12

#arithematic operrators

#(+,-,*,/,//,%,**) [these operaters are used between numbers]

print(a+b) #42
print(b-a) #18
print(a*3) #36

print(13.2*5) #66.0 (final ans will be in float)
print(30/6) #5.0 (because p/q is float)
#basic division will always give you ans in float

print(int(20/4)) #5
print(20//5) 
#this will automatically change your data type into integer

print(26%5)
# % -> this operator will give you remainder

print(12**2)
# ** -> this operater is use for power calculation

#take input of 3 numbers - priciple , rate , time 
#calculate there simple interest

# p = int(input("tell your principal amount:-")) #10000
# r = float (input("tell ur rate of interest:-")) #7.2
# t = int(input("tell ur time in years :-")) #4

# si = (p*r*t)/100
# ci = (p*(1+(r/100))**t) - p
# print(f"your simple interest is{si}") #2880.0

# print(f"your compound interest is{ci}") #3206.23

#assignment operators
#shorthand operators
#(+=,-=,*=,/=,//=,%=,**=)
a = 10
a += 10
a += 10
print(a)

#comparision operators (results will always be in boolean)
#(==,!=,<, >, <=, >=,)

print(4 >= 5)
print(22 == 22)
print(24 != 32)
print(10<=20)

a = 10
b =20
c = 30
d = 5

#logical operators
#(and , or, not)
#and operator
# -> all the comparisions must be true then only the result will true
#if even a single comparisions is false whole result will be false

print(c>b and c>a and c>d)

#or operator
#out of all the comparisions if even a single comparision is true then the whole
#result will be true

print(12 != 12 or 34 >56 or 78 != 78 or 34 <78)

#not operator 
#this operator convert true to false to true

print( not 12 == 12)
print((not 12 != 45 or 12==  34 or not bool(0))or (23 == 23 and 45 != 34 and 34 >89))

#control flow statements
#if else
#loops
#functions

#if else
"""age =  int(input("tell your age :- "))

if age >= 18 : #indentation apne ap lg jaata he if ke andr 
    print("yes u can vote")
else :
    print("no you cannot vote") """

#take two inputs a and b and find the greater number
"""
a = int(input("the first number is :-"))
b = int(input("the second number is :-"))

if a > b :
    print(f"{a} is greater than {b}")
elif b >a :
    print (f"{b} is greater than {a}")
else:
    print("both the numbers are equal")
    
"""




 