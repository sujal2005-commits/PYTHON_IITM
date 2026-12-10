#finding whether the given number is palindrome or not.
#With the help of while loop.
'''
num = int(input("Enter a number:"))
absNum = abs(num)
rev = absNum%10
absNum = absNum//10
while(absNum>0):
    r = absNum%10
    absNum = absNum//10
    rev = rev*10 + r
if (num<0):
    rev = rev - 2*rev
if (rev == num):
    print("The number is palindrome")
else:
    print("The number is not palindrome")
    '''
#with the help of for loop.
num = int(input("Enter a number:"))
absStrNum = str(abs(num))
rev = ''
for c in absStrNum:
    rev = c +rev
if (num<0):
    rev = '-' + rev
if (num == int(rev)):
    print("The number is palindrome")
else:
    print("Not a palindrome")
    