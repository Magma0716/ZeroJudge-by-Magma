try:
	while True:
		n, m = map(int,input().split())
		
		if m==0 or m==1 or n<m:
			print('Boring!')
			continue
		
		arr = []
		while n:
			arr.append(n)
			n //= m
		
		isBoring = False
		for i in arr[:-1:]:
			if i%m != 0:
				isBoring = True
				break
		
		if isBoring:
			print('Boring!')
		else:
			print(*arr)
		
except:
	pass