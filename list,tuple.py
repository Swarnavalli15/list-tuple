#List
#sum of list
lst = [1, 2, 3, 4]
print(sum(lst))
#Largest number
lst = [10, 45,23]
print(max(lst))
#Smallest number
lst =[15, 9, 13]
print(min(lst))
#Remove duplicates
lst =[1, 2, 2, 3]
print(list(set(lst)))
#copy list
lst =[1, 2, 3]
copy = lst.copy()
print(copy)
#Reverse list
lst =[1, 2, 3]
print(lst[::-1])
#Different data types
lst = [10, "Hi",2.5,True]
print(lst)
#Remove empty elements
lst = [1, "",2]
print([i for i in lst if i])
#Append Second list
a = [1, 2]
b = [3, 4]
a.extend(b)
print(a)
#Random item
import random
lst =[1, 2, 3]
print(random.choice(lst))
#Even,odd
lst =[1, 2, 3, 4]
even = [i for i in lst if i % 2 == 0]
odd = [i for i in lst if i % 2 != 0]
print(even, odd)
#sort list
lst = [5, 2, 1]
lst.sort()
print(lst)


#Tuple
#reverse tuple
t = (1, 2, 3)
print(t[::-1])
#Access 20
t = (10, 20, 30)
print(t[1])
#copy element
t =(10, 20, 30, 40)
print(t[1::3])
#check all same
t =(5, 5, 5)
print (all(i == t[0] for i in t))
#single item tuple
t =(50)
print(t)
#swap tuple
t1, t2 = (1, 2),(3, 4)
t1, t2 =t2, t1
print(t1, t2)
#unpack tuple
t =(1, 2, 3, 4)
a, b, c, d =t
print(a, b, c, d)


















