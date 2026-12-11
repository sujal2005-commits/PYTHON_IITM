#TUPLE
t =(8,4,8,5,2,4,5,6)
print(t)

t = tuple(range(10))
print(t)
'''
l=[5,4,2,6,62,4]
print(l)
l.append(6)
l.remove(2)
print(l)'''

'''t = (2,7,8,9,45,62,5)
print(t)
#t.append(114)
print(t)
#t.remove(7)
# A tuple is unchangeable.
#A list can be changed.'''
import string
alpha = string.ascii_letters
print(alpha)
print(set(alpha))
#print(list(alpha))
print(tuple(alpha))

x = 'sudarshan#%^&*$IndiaBharath()Karnataka$%Punjab#Tamil Nadu'
l = list(x)
print(l)
r = []
for p in l:
    if p in alpha:
        r.append(p)
print(r)

l = list(range(10))
t = tuple(range(10))
print(l,t)
print(l.__sizeof__(), t.__sizeof__())
#When we are sure of the list that we are handling and we are 
#also sure that it never changes, then urse a tuple.
