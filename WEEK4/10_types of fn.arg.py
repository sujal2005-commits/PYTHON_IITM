def add(a,b,c):
    return(a+b-c)

print(add(20,30,40))

# Positional arguement : in this type of arguement we have
#to ensure the position of assigned variable for favourable arguement  
def add(c,a,b):
    return(a+b-c)

#10+40-12
print(add(12,10,40))


#(c,a,b)=parameters
# the numbers inside the print function or 
#the input number is said to be arguement.


# Keyword arguement 
print(add(a=10,b=40,c=12))

# number of parameters should be equal to number of arguements.
#print(add(10,20))

#soln of above arguement is using default arguements.
def add(c,a =20,b =30):
    return(a+b-c)

print(add(40,10))
print(add(40,10,50))
#Default argument get in use when we don't give
#input to any parameter in arguement.

#Difference between print and return in function.????

