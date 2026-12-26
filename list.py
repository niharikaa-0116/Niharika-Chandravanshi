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



