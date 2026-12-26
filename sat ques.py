#que1: HCF(highest common factor)
# a = int(input("enter your 1st number :-"))
# b = int(input("enter your 2nd number:-"))

# hcf = 1 #assume
# for i in range(1,a+1):
#     if a%i == 0 and b%i == 0:
#         hcf = i
# print(hcf)




#check whether a number is a perfect square

# n = int(input("enter your number:-"))

# for i in range(1,n+1):
#     if i*i ==n :
#         print(f"{n} is a perfect square")
#         break

# else :
#     print(f"{n} is not a perfect square")

#que : 1028 -> 1+ 0+2+8

# n = 1028
# sum = 0

# for i in str(n):
#     sum = sum + int(i)
# print(sum)

#armstrong number
# n = 153
# power =len(str(n))
# sum = 0

# for i in str(n):
#     sum += int(i) ** power

# if n == sum :
#     print(f"{n} is an armstrong number")
# else :
#     print(f"{n} is not a armstrong number")


n = 1221
rev = str(n) [::-1]

if int(rev) == n:
    print("paillndrome")
else:
    print("not a paillndrome")

    #FDE
    #QUANTUM COMPUTING
    #HUMANOID



#que 1) find the largest digit in a number
# n = int(input("enter your name:-"))
# largest = 0
# while n>0:
#     z = n%10
#     if z > largest:
#         largest = z
#         print(largest)
#     n=n//10

#que.2) replace spaces with hyphens
text = input("enter your text:-")
result = ''
for ch in text:
    if ch == ' ':
        result = result + '-'
    else:
        result = result +ch
print(result)