try:
	while True:
		a = list(input())
		b = list(input())
		
		arr = []
		for i in range(len(a)):
			for j in range(len(b)):
				if a[i] == b[j] and a[i] != ' ' and b[j] != ' ':
					arr.append(a[i])
					a[i] = -1 
					b[j] = -2
		print(''.join(sorted(arr)))
except:
	pass