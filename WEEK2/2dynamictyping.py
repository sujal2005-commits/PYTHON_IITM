#We are trying to illustrate what we call the dynamic typing.
n=10
print(type(n))
#n=int(n/2)
n=n/2
print(n,type(n))

a_5= 6
print(a_5)

#The variable name is decided by case sensitivity 
#rather than spelling of the variable.
roll=5
Roll=6
ROLL=9
print(roll,Roll,ROLL)
x,u=4,5
print(u,x)
x=y=z=56
print(x,y,z)
#swapping values of variables.
x,y=1,2
print(x,y)
x,y=y,x
print(x,y)

#deleting a variable.
x=66
print(x)
del(x)
print(x)