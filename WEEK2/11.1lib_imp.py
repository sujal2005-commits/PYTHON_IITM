#Type 1 
'''import calendar
#print(calendar.month(2026, 1))
print(calendar.calendar(2026))
'''
#Type 2
'''from calendar import*
print(calendar(2021))
print(month(2026,6))'''

#Type 3
'''from calendar import month,calendar
print(month(2021,10))
print(calendar(2021))'''

#Type 4
'''import calendar as C
print(C.month(2122,4))
#print(calendar.month(2021,4)) if we excute this snippet it will show an error because we imported calendar as C rather than calendar.
'''

'''#Type 5
from calendar import month as A
print(A(2222,2))'''

#type 6
'''from calendar import calendar as Z , month as A
print(Z(2022))
print(A(2012,5))'''
