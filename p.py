""" sheet 01 question (day 1)"""

"""1. take inputs of two numbers and add them.
input : 10, 20
output:30
"""
a = 10
b = 20
print(a+b)

""" 2. take input of two numbers and subtract the second number from the first number.
input:20,8
output:12
"""
a =20
b = 8
print(a-b)

"""3. take input of two numbers and multiply them.
input:5,6
output:30
"""
a = 5
b = 6
print(a*b)

""" 4.take input of two numbers and divide the first number by the second number
input:20,4
output:5.0
"""
a = 20
b = 4
print(a/b)

"""5.take input of marks of 3 subjects and calculate the average marks
input:70,80,90
output:80.0"""

a = 70
b = 80
c = 90
print((a+b+c)/3)

"""6. take input of a price and quantity and calculate the total cost
input: price = 50 , quantity =3 
output : 150"""
p = 50
q = 3
print(p*q)

"""7. take input of a number and find its square.
input:5
output:25"""
a = 5
print(a**2)

""" 8.take input of total minutes and convert them into hours and remaining minutes
input :135
output:2 hrs 15mins"""
a = 135
hours = a//60
minutes = a%60
print(f"{hours} hours and {minutes} minutes")

"""9. take input of a number and find its remainder when divided by 5.
input:17
output:2"""
a = 17
print(a%5)

"""10. take input of two numbers and calculate the first number raised to the power of the second number
input:2,3
output:8"""
a = 2
b = 3
print(a**b)


"""sheet 02 ques (day 2)"""
#check not equal
""" 1) take input of two numbers adn check whether
both numbers are not equal
input":10 15
output :true"""

a =10
b =15
print(a!= b)

#add using assignment operator
"""2) take a number as input and add 10 to it using an 
assignment operator
input:25
output:35"""

a = 25
a += 10
print(a)

#subtract using assignment operator
"""3) take a number as input and subtract 5 from it using
 an assignment operator 
 input:30
 output:25"""

a = 30
a -= 5
print(a)

#check greater than and equals to
"""4) take input of two numbers and check whether the first nymber
 is greater than or equal to the second number
   input: 20 20
    output: true """

a =20
b = 20
print(a>=b)

#check equals
""" 5) take input of two numbers and check whether
both numbers are equals
input;15 15
output:true"""

a = 15
b = 15
print(a==b)

#sheet 03 (day 3)
#1) #take input of a number and check whether it is positive or negative
#input:5
#output:positive
"""
a = int(input("enter the number:-"))
if a > 0 :
    print(f"{a}is a positive number")
elif a < 0 :
    print(f"{a}is a negative number")
else :
    print(f"{a}is equal to zero") """

#2) take input of a number and check whether it is even or odd
#input:8
#output:even
"""
a = int(input("enetr the number"))
if a %2 == 0 :
    print("the number is even")
else :
    print("the number is odd")
"""

#3) take input of two numbers and print the
#greater number 
#input : 10,20
#output : 20
"""
a = int(input("enter your 1st number :-"))
b = int(input("enter your 2nd number:-"))

if a > b:
    print(f"{a} is greater number")
else :
    print(f"{b} is greater number")
    """

#4) check input of two number and chck whether they are equal or not
#input :10 10
#output :equal 
"""
a = int(input("enter 1st number:"))
b = int(input("enter 2nd number:"))

if a == b:
    print("numbers are equal")
else :
    print("not equal")

    """
#5) take marks as input  if marks are 40 print pass otherwise fail
"""
marks = int(input("enter your marks :-"))

if marks >= 40 :
    print("pass")
else :
    print("fail")
    """
#6) take input of a number and check whether it is zero or not
"""

a = int(input("enter your number:-"))

if a == 0 :
    print(f"{a} is equals to zero")
else :
    print(f"{a} is not equals to zero") 
    """