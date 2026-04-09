import math
try:
	while True:
		n, day = map(int,input().split())
		n = math.ceil( (-2*n + 1 + math.sqrt(4*n*n-4*n+1+8*day))/2 ) + (n-1)#if not from 1
		print(n)
except:
	pass