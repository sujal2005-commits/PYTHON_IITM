l = list(range(10))
print(l)
l.append("sudarshan")
l.append("India")
l.append(2.71)
l.insert(11,5)
#insert add elements at the specified index of the list.
print(l)
#in command is used to check if an element is present in the list or not
print(5 in l)
print(89 in l)
print("sudarshan" in l)
print("india " in l)
'''l=list(range(10000000))
print(l[2])
print(l[len(l)-1])
print("sudarshan" in l)'''


# SETS 
y ={1,7,6,4,8,2,1}
print(type(y), type(l))
print(y)
#in the sets repetition of elements is not allowed.
m = set(range(10))
print(m)
a = list(range(10000000))
b = set(range(10000000))

print("ram" in b)
#Searching is easier in setrs than in lists because sets are implemented using hash tables.
#Memory allocation of sets are greater than lists.
import sys
s = list(range(100))
m = set(range(100))
print(s ,"\n", m)
print(sys.getsizeof(s))
print(sys.getsizeof(m))


