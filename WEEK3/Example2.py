# number of digit in the given number.
'''num = abs(int(input("Enter a number:")))
digits = 1
while(num >9):
    num =  num//10
    digits = digits + 1
print("number of digits:", digits)'''

num= abs(int(input("Enter a number:")))

strNum = str(num)
digits = 0

for c in strNum:
    digits = digits + 1

print("number of digits:",digits)

