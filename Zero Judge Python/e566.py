import math

try:
    while True:
        n, m = map(int,input().split())
        
        if m==0 or m==1:
            print('Boring!')
            continue
        
        times = math.log(n,m)
        if abs(times - round(times)) < 0.0000001:
            arr = [n//(m**x) for x in range(round(times)+1)]
            print(*arr)
        else:
            print('Boring!')
except:
    pass