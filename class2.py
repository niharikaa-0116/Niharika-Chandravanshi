#loops

#control flow statements - L00PS 

#two types of loops
#1) For loop
#2) While loop

#for loop

#in range we have to provide "stop" position otherwise error is generate
a = range(10,20)
for var in a :
    print(var)
#a thing in which we can run a loop is called itrative

a = range(100)
for var in a :
    print("ash")
for i in range(1,100):
    print("stupid")

# 20 -> 70
for i in range(20, 71) :
    print(i)
#-20->20
for i in range (-20 , 21):
    print(i)
#80 ->-50
for i in range (80,-51,-1): #(for direction we give steps -1 becoz it cannot work in 1)
    print(i)

#print the table of 5
for i in range(5,51,5) :
    print(i)

# a = int(input("tell your number ->"))
# for i in range(a,a*10+1,a):
#     print(i)

#145 (is a strong number)
# 1!  4!  5!
# 1 + 24 + 120
#145

# practice ques

# n = int(input("enter your number->"))
# for i in range(n):
#     print("hello wolrd")

#print natural number
# n = int(input("enter your number:"))
# for i in range(1,n+1):
#     print(i)

#reverse a loop and print n to 1
# n = int(input("enter your number:"))
# for i in range(n,0,-1):
#     print(i)

#print 5 table like 5*1=5
# n = int(input("enter your number:"))

# for i in range(1,11):
#     print(f"{n} x {i} = {n*i}")

#sum up to n terms
# n = int(input("tell your number :"))
# sum = 0
# for i in range(1,n+1):
#     sum = sum + i
# print(f"your sum till {n}is {sum}")

#factorial of a number
# n = int(input("enter your number :"))
# fact = 1
# for i in range(1,n+1):
#     fact = fact * i
# print(fact)

#print the sum of all even and odd number in a range seprately
# n = int(input("enter your number :"))
# odd_sum = 0
# even_sum = 0

# for i in range(1,n+1):
#     if i %2 != 0 :
#         odd_sum = odd_sum + i
#     else :
#         even_sum = even_sum + i   
# 
# print(f"your even sum is {even_sum} and your odd sum is {odd_sum}")

# n = int(input("enter your number"))

# for i in range(1,n+1):
#     if i %3 ==0 and i %5 ==0 :
#         print(i)
# n = int(input("tell your number:"))
# for i in range(1,n+1):
#     if i%3 == 0 or i%5 == 0:
#         print(i)

#print all the factors of a number

# n = int(input("enter your number:"))
# for i in range(1,n+1):
#     if n%i == 0:
#         print(i)

# n = int(input("enter your number"))
# count = 0
# for i in range(1,n+1):
#     if n%i == 0:
#         count = count + 1
# if count == 2:
#     print("prime")
# else :
#     print("not a prime number")

#print the sum of all the factors of a number, 50 - 1 + 2+ 5+10+25= 43

# n = int(input("enter your number"))
# sum = 0
# for i in range(1,n): #1,n//2+1()
#     if n%i == 0:
#         sum = sum + i
# print(sum)

# n = int(input("enter your number :"))
# sum = 0
# for i in range(1,n//2+1):
#     if n%i == 0:
#      sum = sum+i
# print(f" the sum of all the factors is {sum}")

#accept a number and chck if it a perfect number or not

# n = int(input("enter your number:"))
# sum = 0
# for i in range(1,n//2+1):
#     if n%i == 0 :
#         sum = sum +i
# if sum == n :
#     print("perfect number")
# else :
#     print("not a perfect number")

#break , continue , else
#if we put i = 3 then add break then it cannot run 3 ,4,5....n

# for i in range(1,6):
#     if i == 3:
#         break
#continue
# for i in range(1,6):
#     if i==3:
#         continue
#(jb bhi continue lgate he like jis number pr lgae ge to vo print nhi hoga
#for ex range(1,6)& if i ==3 to 1 2 4 5 tk print chlega but 3 pr nhi cause vha continue lga hai)

# for i in range(1,6):
#     print("hru")

#     print("wiyn")
#     continue

#     print("wrud")

# for i in range(1,6):
#     print("how are you")
#     if i == 3:
#         break

# else :
#     print("break was not encountered")


# for i in range(1,101):
#     if i%2 != 0 :
#         continue
#     print(i)

# n = int(input("enter your number :"))
# count = 0
# for i in range(1,n+i):
#     if n %i == 0:
#         count = count + 1
# if count == 2:
#     print("prime number")
# else :
#     print("composite number")        

#approach 2

# n = int(input("enter your number :-"))

# for i in range(2,n//2+1):
#     if n%i == 0:
#         print("your number is composite")
#         break
# else :
#     print("your number is prime")

#HCF of 2 numbers
# a = int(input("enter your 1st number:-"))
# b = int(input("enter your 2nd number:-"))

# if a > b:
#     for i in range(b,0,-1):
#         if a%i == 0 and b%i == 0:
#             print(f"HCF is {i}")
#             break
# else :
#     for i in range(a,0,-1):
#             if a%i == 0 and b%i == 0:
#                 print(f"HCF is {i}")
#                 break


#LCM of 2 factor
# a = int(input('enter your 1st number:-'))
# b = int(input("enter your 2nd number:-"))

# if a > b:
#     for i in range(1,a+1):
#         if a*i % b == 0 :
#             print(f"LCM is {a*i}")
#             break 
# else :
#     for i in range(1,b+1):
#             if b*i % a == 0 :
#                 print(f"LCM is {b*i}")
#                 break 
#while loop
# a = 1
# while a<= 1000:
#     print(a)
#     a = a+ 2


# n = int(input('enter your number:-'))
# while n >0:
#     print(n%10)
#     n = n//10


#sukm of all the n number
# n = int(input('enter your number:-'))
# sum = 0

# while n> 0:
#     sum = sum +n%10
#     n = n//10
# print(sum)


#print the number in reverse order and chck its pallindrome or not

# n = 629
# copy = n
# rev = 0
# while n >0:
#     rev = rev*10 + n%10
#     n = n//10
    
# if rev == copy:
#         print("same number")#pallindrome
# else:
#         print("not same")

# n = 122
# rev = 0
# while n >0:
#     rev = rev*10 + n%10
#     n = n//10
#     print(rev)


#stong number
# n = int(input('enter your number:-'))
# copy = n
# sum = 0
# while n>0:
#     z=(n%10)
#     fact = 1
#     for i in range(1,z+1):
#         fact = fact *i
#     sum = sum + fact
    
#     n=n//10

# if copy == sum :
#     print('your number is strong')
# else:
#     print("your number is not a strong number")


#find all the digits that are prime in a number
# n = int(input("enter your number:-"))
# while n>0:
#     z =n%10
#     if z==2 or z==3 or z==5 or z==7:
#         print(z)
#     n=n//10


# n = int(input)
#     for i in range(2,n//2+1):
#         if n%i == 0:
#             print("not a prime number")
#             break
#     else:
#         print("prime")



#find all the prime numbers in range from 1 - n
# a = int(input("enter your range:-"))
# for j in range(2,a+1):
#     n = j #if uh want uh can run this loop on j and dont make n variable
#     for i in range(2,n//2+1):
#         if n%i == 0:
    
#             break
#     else:
#         print(n)

# n = int(input("enter your number:-"))
# copy = n
# sum = 0
# while n>0:
#     z = n%10
#     fact = 1
#     for i in range(1,z+1):
#         fact = fact * i
#     sum = sum + fact
#     n=n//10
# if sum == copy :
#     print("strong number")
# else:
#     print("not a strong")

#print all the strong number in a range(1-n)
# a = int(input("enter your range:-"))
# for j in range(1,a+1):
#     n = j
#     copy = n
#     sum = 0
#     while n>0:
#         z = n%10
#         fact = 1
#         for i in range(1,z+1):
#             fact = fact * i
#         sum = sum + fact
#         n=n//10
#     if sum == copy:
#         print(j)
