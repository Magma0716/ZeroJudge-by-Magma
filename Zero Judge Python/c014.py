
while True:
	a, b = input().split()
	if a=='0' and b=='0': break

	diff = len(a) - len(b)
	
	if diff > 0:
		b = '0'*abs(diff) + b
	elif diff < 0:
		a = '0'*abs(diff) + a	
	
	#main
	a = a[::-1]
	b = b[::-1]
	
	count = 0
	temp = 0
	carry = 0
	for i in range(len(a)):
		
		temp = int(a[i]) + int(b[i]) + carry
		if temp >= 10:
			carry = 1
			count += 1
		else:
			carry = 0
				
	if count == 0:
		print('No carry operation.')
	elif count == 1:
		print('1 carry operation.')
	else:
		print(f'{count} carry operations.')
	