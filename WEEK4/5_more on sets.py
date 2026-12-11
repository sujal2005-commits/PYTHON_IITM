st = {1,2,3,4,5}
print(st)
A = {1,2,3}
B = {3,4,5}
#UNION.
C1 = A.union(B)
C2=A | B
print( C1 , C2)
#INTERSECTION.
C1 = A.intersection(B)
C2 = A & B
print(C1, C2)
#DIFFERENCE
C1 = A.difference(B)
C2=A - B
print(C1,C2)
