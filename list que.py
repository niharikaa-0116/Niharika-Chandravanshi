#que 1) print positive and negative elements separately and ignore zero
l = [10,16,30,5,-1,0,-20,-8]
print("positive")
for i in l:
    if i>0:
        print(i)

print("negetive")
for i in l:
    if i<0:
        print(i)

#que 2) calculate the average mean of all elements in a list.
a = [10,20,30,40]
n = len(a)
sum = 0
for i in a:
    sum += i
print(f'your average mean is {sum/n}')

#que 3) write a python program to remove duplicate elements from a list 
#while keeping their original order
a = [1,2,2,3,1,4,4,5]
res = []
for i in a:
    if i not in res:
        res.append(i)
print(res)

#que 4) find the greatest element in the list
a = [2,96,145,69,77,20]
max = a[0]
for i in range(1,len(a)):
    if a[i]>max:
        max = a[i]
print(f'the greatest element is {max}')

#que 5) find the second greatest element in the list
list = [2,34,56,78,12,98,43] 
max = list[0]
for i in range(1,len(list)):
    if list[i] > max:
        max = list[i]
list.remove(max)

sec_largest = a[0]
for i in range(1,len(list)):
    if list[i]>sec_largest:
        sec_largest = list[i]
print(f'your secon largest element is {sec_largest}')

#que6) write a python program to sort the elements of a list
# ascending order without using the built - in sort()
a = [64,34,25,12,22,11,9]
for j in range(len(a)-1):
    for i in range(len(a)-1-j):
       if a[i]> a[i+1] :
        a[i],a[i+1] = a[i+1],a[i]
print(a)