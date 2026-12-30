#List

#syntax of list
l = [12,13,14,15,26,37]
print(l)

#superpowers of list

# 1) heterogenous nature
#a list can store anykind of data type at the same time
#example-
a = [12,34.2,'hello',[1,2,3],True,(1,2,3),print('hello')]
print(a)

#2) ordered 

a = [10,20,30,40,50]
print(a[0])
print(a[0:3])

#3) mutable -> mean changable
#you can change any value of a list .
a = [10,20,3,40,50]

a[2] = 30
print(a[2])

#4) duplicates
#list can store duplicate items
a = [12,12,12,12,12]


#list traversing

a = [10,20,30,40,50]

#method 1 -> traversing over elements

for i in a:
    print(i)

#method 2 -> iterating over index

for i in range(len(a)):
    print(a[i])

a =[10,20,30,40,50,60,]
a.append(70)
print(a)

# a.clear()
# print(a)

b = a.copy()
print(b)

print(a.count(10))

a =[10,20,30,40,50,60,]

a.extend([1,2,3,4])
print(a)

a = [10,20,30,40,50,60,]

print(a.index(10))

a = [10,30,40,50,60,]
a.insert(1,20)#indexing,object
print(a)

a = [10,20,30,40,50,60,]
print(a.pop(3))

#questions
a = [10,23,67,12,45,23,90]
for i in range(len(a)-1,-1,-1):
    print(a[i])

a =[10,23,67,12,45,23,90]
b = []
for i in range(len(a)-1,-1,-1):
    b.append(a[i])
print(b)

#pallindrome list question
a = [10,20,30,20,10]
b =[]
for i in range(len(a)-1,-1,-1):
    b.append(a[i])

if a==b:
    print("pallindrome list")
else:
    print("not pallindrome")

#mean question
#calculate the average of all elemets in a list
#example - input =[10,20,30,40] output : mean =25.0

a=[1,2,3,4,5]
n =len(a)
sum =0
for elem in a :
    sum += elem
print(f"mean is {sum/n}")

#write a python program to remove duplicate elements from a list while keeping
#input:[1,2,2,3,4]
#output:[1,2,3,4,]

n = [1,3,4,5,3,4,5]
res = []
for i in n:
    if i not in res :
        res.append(i)
print(res)


#find the largest element in the list

l =[10,20,30,40,50,60]
max = l[0]
index = 0
for i in range (1,len(l)):
   if l[i] > max:
       index = i
       max = l[i]
print(f" your largest number is {max} at {index} index")


#sorting in list (bubble sort algorithm)
l =[12,67,13,87,34,89,70,54,24]
for j in range(len(l)-1):
    for i in range(len(l)-1-j):
        if l[i] > l[i+1] :
            l[i],l[i+1] = l[i+1],l[i]
print(l)


# a.sort()
# print(a)


#searching
#1) linear search
# a = [12,45,67,23,89,34,78,0]
# target = int(input("please tell your number"))
# for i in range(len(a)):
#     if a[i]== target:
#         print("element found")
#         break
# else:
#         print('not found')

#binary search
a =[10,20,30,40,50,60,70,80,90]
t = 80
start = 0
stop = len(a)-1
while start <= stop:
    mid = (start + stop)//2
    if a[mid] == t:
        print('element found')
        break
    elif t > a[mid]:
        start = mid + 1
    elif t< a[mid]:
        stop = mid -1
else:
    print("element not found ")

#write a python program to rotate a list to the right by k positions using a loop
a = [1,2,3,4,5]
k = 2

for i in range(k):
    last = a.pop()
    a.insert(0,last)
print(a)

#find the second greatest element
a = [2,96,69,77,145,20]
max = a[0]
for i in a:
    if i>max:
        max=i
a.remove(max)

sec =a[0]
for i in a:
    if i>sec:
        sec = i
print(f"the largest second number is {sec}")


a = [2,96,69,77,145,20]
max = a[0]
for i in range(1,len(a)):
    if a[i]>max:
        max = a[i]
a.remove(max)  

sec = a[0]
for i in range(1,len(a)):
    if a[i]>sec:
        sec = a[i]
print(f"your second largest elemnt is {sec}")


#merge two sorted lists without using sort()
#write a python program to merge two sorted lists into a single 
#sorted list without using the sort() function or any sorting algo.
# ex- a=[1,4,7,10] b =[2,3,8,9] output - [1,2,3,4,7,8,9,10]
a = [1,4,7,10]
b = [2,3,8,9]

r = a + b
for j in range(len(r)-1):
    for i in range(len(r)-1-j):
        if r[i]>r[i+1]:
            r[i],r[i+1] = r[i+1],r[i]
print(r)
