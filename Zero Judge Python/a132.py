arr = []
while True:
	In = int(input())
	if In == 0: break
	arr.append(In)
	
 
for i in arr:
	binary = bin(i)[2::]
	print(f'The parity of {binary} is {list(binary).count("1")} (mod 2).')
