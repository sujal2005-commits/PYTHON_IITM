d = {'key': 'value'}
# every key must be unique,
# duplication is allowed in values.
d = {0: 0, 1: 1,2: 4,3: 9,4:16}
for key in d:
    print(key,d[key],end="  ")

print("\n")
print(d.keys())
print(d.values())
print(d.items())
   