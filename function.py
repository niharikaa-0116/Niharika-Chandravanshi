#functions

# a = 121
# b = 223
# c =781
# d = 375

# copy = a
# rev = 0
# while a>0:
#     rev = rev*10+ a%10
#     a=a//10

# if copy == rev:
#     print('palindrome')
# else:
#     print("not palindrome")

#the problem is we cannot use this code for multiple variables
#it can be only used for(a)

#solution to this problem is function and lests see the syntax

#inbuild functions
#example:- print(),input(),int(),float()

#user defined functions
#ex- def hello():


def hello():
    print("hello how are you")

hello()


a=121
b =235
c=345
d=455
def palindrome(a): #a is parameter
    
    copy=a
    rev =0
    while a>0:
        rev =  rev *10 +a%10
        a=a//10

    if copy == rev:
        print("palindrome")
    else:
        print('not palindrome')
palindrome(a)
palindrome(b)
palindrome(c)
palindrome(d)


#parameters and argumnets

#you can have multiple argument and parameters
def addition(a,b,c):
    print(f"your 3 numbers sum is {a + b + c}")

addition(2,2,2)

#Types of argument/parameters
#1) positional argument : jese value put krenge vesi hi position rhegi jese a b c or mene put ki 5 6 7 mean a = 5 b = 6 c 7
def info(name,age,number,email):

    print(f"your name is {name}")
    print(f"your age is {age}")
    print(f"your number is {number}")
    print(f"your email is {email}")

'''#situation 1 -> you have to provide age before name'''

#you have default argument ->
info(age = 23, name = 'ash', number = 1234,email = 'niha@gmail.com')

#you cannot use any positional arguments after keyword arguments

'''situation 2 -> you dont have the number of one student'''
#here we can use default parameters
def info(name,age,email,number= None):

    print(f"your name is {name}")
    print(f"your age is {age}")
    print(f"your number is {number}")
    print(f"your email is {email}")

info("ash",20,'abcd@21')

#after default parameters you cannot write normal parameteres

#stack memory
def hello1():
    hello2()
    print("hello1")

def hello2():
    hello3()
    print("hello2")

def hello3():
    hello4()
    print("hello3")

def hello4():
    print("hello4")

hello1()

#return keyword
def hello():
    print("how are you")
    return "what is ur name" #return break ke jese kaam krta hai iske baad agn return
print(hello())               #kr ke kuch likhenge toh vo execute nhi kregi
#a = hello()
#print(a)


#print numbers from 1 to 500
#you cannot use for and while loop
#you cannot write print 500 times
def numbers(n):
    if n == 501:
        return None
    print(n)
    numbers(n+1)
    
numbers(1)


