try:
    while True:
        a=int(input())
        arr=list(map(int,input().split()))
        arr=arr[::-1]
        arr.pop(0)
        sum=0
        for i in range(0,len(arr)):
            sum+=(i+1)*arr[i]*(a**i)
        print(sum)
except EOFError:
    pass