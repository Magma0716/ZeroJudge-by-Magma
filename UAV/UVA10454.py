import math as m
n = int(input())

for i in range(n):
	sum,diff = map(int,input().split())
	
	a = (sum+diff)/2
	if m.floor(a) != a:
		print('impossible')
		continue
	
	a = int(a)
	b = sum - a
	print(a, b) if b>=0 else print('impossible')	  