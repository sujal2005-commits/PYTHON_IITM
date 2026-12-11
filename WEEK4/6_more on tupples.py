t = 1,2,3
print(t,type(t))
x,y,z=t
print(x,y,z)
t =(4)
print(t,type(t))
m =(5,)
# if you want to make a single element tuple we have to add a comma after 
# that element otherwise it will be counted as integer .
print(m,type(m))
t = ([1,2],['a','b'])
print(t)
t[0][0]=100
print(t,type(t))
#We cannot modify the value inside the tuple but we
#can modify the value of list which is inside the tuple .
# And in Python programming this method is known as hashable .
t1 =(1,2,3)
t2 = ([1,2,3],)
# if the values inside tupple is mutable then it is known as unhashable and if the 
# values inside the tuple is non-mutable then it is hashable.