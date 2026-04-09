try:
    while True:
        n, m = map(int,input().split())
        
        if n==0 and m==0:
            break
        
        arr = []
        for _ in range(n):
            arr.append(int(input()))

        arr = sorted(arr, key=lambda x : (
            x%m if x>=0 else -(abs(x)%m),
            0 if x%2==1 else 1,
            -x if x%2==1 else x
        ))

        print(n, m)
        print('\n'.join([str(i) for i in arr]))
    print('0 0')    
except:
    pass

'''
input like this
3 3
1
2
3
3 3
1
2
3
0 0
'''