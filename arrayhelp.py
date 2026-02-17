
                   # Arrays

import array
import numpy

'''vals = array('i',[5,6,7,8,-9])
print(vals.buffer_info())

print(vals.typecode)

vals.reverse()

for i in range(5):
    print(vals[i])

newarray = array(vals.typecode,(a for a in vals))
for e in newarray:
    print(e)

i=0
while i<len(vals):
    print(vals[i])
    i+=1

arr = array('i',[])
n = int(input("Enter the length of array "))
for i in range(n):
    x = int(input("Enter the next value "))
    arr.append(x)
print(arr)

val = int(input("Enter the value for search "))
k=0
for e in arr:
    if e == val:
        print(k)
    k = k+1
print(arr.index(val))

arr = array([1,2,3,4,5,6])
print(arr)2

arr = array([1,2,3,4,5,6])
print(arr.dtype)

arr = array([1,2,3,4,5.0,6])
print(arr.dtype)
print(arr)

arr = linspace(0,15,20)
print(arr)

arr = arange(0,15,2)
print(arr) 

arr = logspace(1,40,5)
print(arr)
print('%.2f' %arr[4])

arr = zeros(5)
print(arr)

arr = ones(5,int)
print(arr)

arr = array([1,2,3,4,5,6])
arr = arr + 5
print(arr)'''

arr1 = numpy.array([1,2,3,4,5,6])
arr2 = numpy.array([7,8,9,10,11])
arr3 = arr1 + arr2
print(arr3)

