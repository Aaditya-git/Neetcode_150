from collections import Counter
s = 'racecar'
t = 'carrace'

if len(s)!=len(t):
    print('False')

print(Counter(s))
print(Counter(t))
