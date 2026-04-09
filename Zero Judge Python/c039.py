try:
	while True:
		a, b = map(int,input().split())
		ta, tb = a, b
		
		if a>b:
			ta, tb = tb, ta
		
		
		sum = 0
		arr = []
		for i in range(ta,tb+1):
			sum = 0
			while(i!=1):
				if i%2==1:
					i = 3*i+1
				else:
					i //= 2
				sum+=1
			arr.append(sum)
			
		print(a, b, max(arr)+1)
except:
	pass