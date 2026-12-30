# que.1) take an integer n as input and print its multiplication table
#from using 1 to 10 using a while loop
#ex- 7 x 1 = 7....

# n = int(input('enter your number:'))
# i =1

# while i<=10:
#     print(f"{n} * {i} = {n*i}")
#     i+=1

#que.2) take an integer n as input and calculate its factorial.
#factorial of 0 is 1. if n is negative ,print factorial is not defined for negative numbers

# n = int(input("enter your number:-"))
# if n<0:
#     print("fact is not defined")
# else:
#     fact = 1
#     i =1
#     while i<=n:
#         fact *= i
#         i +=1
# print(fact)       

#que.3) take an integer n as input and calculate the product of all odd numbers from 1 to n

# n = int(input('enter your number:-'))
# product = 1
# i = 1
# while i<=n:
#     if i%2 != 0:
#         product *= i
#     i += 1
# print(product)


#que.4) take an integer n as input and print its multiplication table
#from 1 to 10 using a while loop
#stop the loop as soon as the result becomes greater than 50(use break)

n = int(input('enter your number:-'))
i = 1
while i<=10:
    result = n*i
    if result>50:
        break
    print(f'{n} * {i} = {result}')
    i += 1
   




