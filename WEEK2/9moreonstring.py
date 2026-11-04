alpha='abcdefghijklmnopqrstuvwxyz'
s='uttarpradesh' 
#we need to write is as vuubsqsbefti
t=''
i=0
k=3
t=t+(alpha[(alpha.index(s[i])+k)%26])
t=t+(alpha[alpha.index(s[i+1])+k])
t=t+(alpha[alpha.index(s[i+2])+k])
t=t+(alpha[alpha.index(s[i+3])+k])
t=t+(alpha[alpha.index(s[i+4])+k])
t=t+(alpha[alpha.index(s[i+5])+k])
t=t+(alpha[alpha.index(s[i+6])+k])
t=t+(alpha[alpha.index(s[i+7])+k])
t=t+(alpha[alpha.index(s[i+8])+k])
t=t+(alpha[alpha.index(s[i+9])+k])
t=t+(alpha[alpha.index(s[i+10])+k])
t=t+(alpha[alpha.index(s[i+11])+k])
#print(alpha[(alpha.index(s[i+12])+1)%26])
print(t)










'''i=2
print(alpha[i])
print(alpha[i+1])
print(alpha[i+2])
'''