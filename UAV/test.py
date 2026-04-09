a, *b ,c = 1,2,3,4,5 
print(b)

from collections import Counter
c = Counter([1,2,3,4,5,6,8,7,4,4,4,4,1,1,1,1])
print(c.most_common(1))

a = {1,2,3}
b = {2,3,4}
print(a & b)

words = ["apple", "banana", "cherry", "date"]
print(sorted(words, key=lambda x: (len(x),x)))

data = [(1, 5), (1, 2), (2, 8)]
print(sorted(data, key=lambda x: (x[0], -x[1])))
