def  add(a,b):
    ans = a+b
    print(ans)

add(1,6)
add(10,72)
def sub (a,b):
    ans = a-b
    print(ans)
sub(10,8)
sub(4,9)
sub(5,6)
def dis(cost,d):
    ans = (cost -(cost*d/100))
    print(ans)

dis(450,10)
dis(7895,22)
dis(100,100)

#add(17,5)+sub(5,3)+dis(100,10)
# In these type of function we are just printing the value
#  not returning it that's why it is showing error 

def add1(a,b):
    ans = a+b
    return ans
a=2
b=15
ans=add1(a,b)+10
print(ans)

def discount(cost,d):
    ans=int(cost -(cost*d/100))
    return ans


print("Enter the cost price:")
c=int(input())
print("Enter the discount price:")
disc=int(input())
print("The final discount is:", discount(c,disc))


