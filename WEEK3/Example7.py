# Find all prime numbers less than the entered number.
#                TEST CASES
# Sr.no           Input           Expected Output
# 1                 9               2,3,5,7
# 2                 15              2,3,5,7,9,11,13
# 3                 3                2
# 4                 2               No output
# 5                 1               No output.

num = int(input("Enter a number: "))

if (num>=2):
    print(2, end = ' ')
for i in range(3,num):
    flag = False
    for j in range(2,i):
        if (i%j==0):
            flag = False
            break
        else:
            flag = True
    if (flag):
        print(i, end = ' ')