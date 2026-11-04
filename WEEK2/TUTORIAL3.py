#Grade of student marks 0 to 100.
 
marks=int(input('Enter the marks:'))
#method 1st.
'''if(marks>=0 and marks<=100):
    if(marks>=90):
      print('Grade A')
    if(marks>=80 and marks<90):
        print('Grade B')
    if(marks>=70 and marks<80):
            print('Grade C')
    if(marks>=60 and marks<70):
                print('Grade D')
    if(marks<60):
      print('Grade E')
else:
       print('invalid input')
'''
#method 2
if(marks>=0 and marks<=100):
    if(marks>=90):
        print('A')
    elif(marks>=80):
        print('B')
    elif(marks>=70):
        print('C')
    elif(marks>=60):
        print('D')
    else:
        print('E')
else:
    print('invalid input')
