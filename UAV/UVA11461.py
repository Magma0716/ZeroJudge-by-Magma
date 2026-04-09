import math
while True:
	a, b = map(int,input().split())
	if a==0 and b==0:
		break
	
	count = 0
	for i in range(a,b+1):
		if i**0.5 == math.floor(i**0.5):
			count += 1

	print(count)