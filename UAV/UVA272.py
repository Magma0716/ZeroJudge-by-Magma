count = 0
try:
	while True:
		arr = list(input())
		
		for i in arr:
			if i == '"':
				if count%2 == 0:
					count+=1
					print('``',end='')
				elif count%2 == 1:
					count+=1
					print("''",end='')
			else:
				print(i,end='')
		print()
except:
	pass