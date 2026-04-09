fib = [1, 2] 
while fib[-1] < 10**16:
    fib.append(fib[-2] + fib[-1])
    
n = int(input())
for _ in range(n):
    
    num = int(input())
    print(f'{num} = ',end='')
    
    # [34,21,13,8,5,3,2,1]
    fibR = fib[::-1]
    isFound = False
    for i in range(len(fibR)):
        if num >= fibR[i]:
            num -= fibR[i]
            print(1,end='')
            isFound = True
        elif isFound:
            print(0,end='')
    
    print(' (fib)')