""" 1) take 3 inputs from user and chck and print the result 
all are equal
any of two equal
(use and or)"""

"""
a = int(input("enter 1st number:-"))
b = int(input("enter 2nd number :-"))
c = int (input("enter 3rd number:-"))

if a == b and b == c :
    print("all are equal")
elif a == b or b ==c or c == a :
    print("any two numbers are equal")
else :
    print("no numbers are equal")
    """

"""2) accept the gender from the user as char and print the 
greeting message
ex- good morning sir"""

# gen = input("enter the gender(M or F) :")

# if gen == "M" or gen == "m" :
#     print("good morning sir")
# elif gen == "F" or gen == "f" :
#     print("good morning mam")
#else :
#   print("good morning LGBTQ")

""" 3) accept a year and chck it is a leap year or not"""

year = int (input("tell your year:-") )

if (year %100 == 0 and year %400 == 0) or( year %100 != 0 and year %4 == 0 ) :
    print("leap year")
else :
    print("not a leap year")

#take both condition in if with "or" and than else statement 