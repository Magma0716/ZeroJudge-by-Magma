fib = [0,1]
for i in range(2,10**4):
	fib.append(fib[i-1] + fib[i-2])
fib = fib[2::]
for _ in range(int(input())):
	
	num = int(input())
	numTemp = num
	ans = []
	
	# find
	# [1,2,3,5,8,13,21,34,55]
	isFinish = False
	while True:
		arr = []
		for j in range(len(fib)):
			if num < fib[j]:
				arr.append(fib[j-1])
				arr.append(num)
				arr.append(fib[j])
			elif num == fib[j]:
				ans.append(j)
				isFinish = True
				break
		if isFinish: break
		#[8,9,13]
		ans.append(fib.index(arr[0]))
		num = num-arr[0]
		
		
		
	final = []
	#print(*ans)
	for k in range(max(ans)+1):
		if k in ans:
			final.append('1')
		else:
			final.append('0')
	print(f'{numTemp} = {"".join(final[::-1])} (fib)')