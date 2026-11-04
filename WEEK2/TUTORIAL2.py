#checking weather number ends with 0 or 5 or any other number.

num = int(input('enter a number:'))

if(num%5==0):
  if(num%10==0):
   print('number ends with 0 ')
  else:
    print('number ends with 5')
else:
  print('ends with other')