#inline nd list comprehension.

#IF ELSE
a=10
b=5
'''
if a<b:
    small = a
else:
    small =b
print(small)
'''
small = a if a<b else b
print(small)   


#LOOPS
#wHILE
a=5
'''
while a>0:
    print(a)
    a-=1
'''
while a>0: print(a); a-=1

#FOR
#LIST COMPREHENSION
fruits = ['mango','apple','banana','orange','pineapple','watermelon']

'''
newlist=[]
for fruit in fruits:
    if 'n' in fruit:
        newlist.append(fruit.capitalize())

print(newlist)
'''
newlist=[fruit.capitalize() for fruit in fruits if 'n' in fruit]
print(newlist)