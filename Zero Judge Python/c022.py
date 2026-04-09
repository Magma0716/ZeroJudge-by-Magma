T = int(input())

for case in range(1,T+1):
	a, b = int(input()),int(input())
	count = sum([x for x in range(a,b+1) if x%2==1])
	print(f'Case {case}: {count}')