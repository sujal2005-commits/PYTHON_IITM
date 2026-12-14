#find out the minimum most in the list l.
#append to the new list x.
#remove the minimum from the original list l.
def min_list(l):
    mini=l[0]
    for i in range(len(l)):
        if l[i]<mini:
            mini=l[i]
    return mini

def obvious_sort1(l):
    x=[]
    while(len(l)>0):
        mini=min_list(l)
        x.append(mini)
        l.remove(mini)
    return x

l=[5,51,595,9562,985]

print(obvious_sort1(l))
    
# Complex Sorting.
def obvious_sort(l):
    x=[]
    while(len(l)>0):
        mini =l[0]
        for i in range(len(l)):
            if l[i]<mini:
              mini=l[i]
        x.append(mini)
        l.remove(mini)
    return x

l=[44,844,84,8,956]
print(obvious_sort(l))
