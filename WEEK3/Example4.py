
num = int(input("Enter a Number:"))

if (num<0):
      print("invaid entry")
else:
        i = 1
        fact = 1
        for i in range(1, num+1):
            fact = fact*i
        
        print(fact)