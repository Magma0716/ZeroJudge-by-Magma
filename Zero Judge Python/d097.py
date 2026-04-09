try:
	while True:
		arr = list(map(int,input().split()))[1::]

		newArr = []
		for i in range(len(arr)-1):
			newArr.append(abs(arr[i]-arr[i+1]))
		
		check = [x for x in range(1, len(arr))][::-1]
		
		newArr = sorted(list(set(newArr)), reverse=True)

		#print(newArr)
		#print(check)		
  
		if check == newArr:
			print('Jolly')
		else:
			print('Not jolly')
except:
	pass