l1=[1,2,3]
l2=[10,20,30]
#Catenation
l12=l1+l2
l21=l2+l1
print(l12,l21)
l1=[0,0,0,0,0,0,0,0,0,0]
print(l1)
#replication
l=[1]*10
print(l)
l=[1,2,3]*5
print(l)
l1=[1,2,3]
l2=[1,2,3]
l3=[1,3,2]
#logical operators
print(l1==l2)
print(l2==l3)
print(l2<l3)
l = [1,2,4]
print(l)
l[2]=3
print(l)
#mutable nd immutable
x =5
y =x
x=10
print(x,y)

l1 = [1,2,3]
l2 = l1
l1[0]=100
print(l1,l2)

l1 =[1,2,3]
l2 = list(l1)
l3 = l1[:]
l4 = l1.copy()

'''
l2[0]=100
l3[1]=200
l4[2]=300
print(l1,l2,l3,l4)'''
l5=l1
print(l1 is l2)
print(l2 is l1)
print(l1 is l3)
print(l1 is l4)
print(l1 is l5)

l =[1,2,3]
l.append(4)
l.insert(2,11)
print(l)
l.pop(3)#removes the specified index
print(l)
l =[2,5,9,6,44,75,5,9,1,3,0,45]
#list sorting.
l.sort()
print(l)
l =[2,5,9,6,44,75,5,9,1,3,0,45]
#list reversing.
l.reverse()
print(l)
l =[2,5,9,6,44,75,5,9,1,3,0,45]
#sorting in decreasing order.
l.sort(reverse=True)
print(l)
