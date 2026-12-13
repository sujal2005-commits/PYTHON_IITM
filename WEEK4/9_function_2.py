#Let us write a few functions on lists.

def list_min(l):
    mini=l[0]
    for i in range(len(l)):
        if (l[i]<mini):
            mini=l[i]
    return mini
def list_max(l):
    maxi=l[0]
    for i in range(len(l)):
        if(l[i]>maxi):
            maxi = l[i]
    return maxi

def list_appendbefore(l,z):
    newl=[]
    for i in range(len(z)):
        newl.append(z[i])
    for i in range(len(l)):
        newl.append(l[i])
    return newl

def list_appendend(l,z):
       newl2=[]
       for i in range(len(l)):
            newl2.append(l[i])
       for i in range(len(z)):
            newl2.append(z[i])
       return newl2

def list_average(l):
    sum = 0
    for i in range(len(l)):
        sum = sum +l[i]
    ans = sum/len(l)
    return ans


A=[1,2,5,9,-4,-5,100,120,-855]
C=[1,2,3]

B =[55,54,5,52,1,2]
print(list_min(A))
print(list_max(A))
print(list_appendbefore(A,B))
print(list_appendend(A,B))
print(list_average(C))

print("Enter a list")
m = int(input("Enter number of elements:"))
l =[]
for i in range(m):
    n = int(input("Enter the elements:"))
    l.append(n)
l.sort()
print(l)