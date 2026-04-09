a=int(input())

for i in range(a):
    arr=list(map(int,input().split()))
    if(arr[0]==0):
        print(f"{(9.6*arr[3])+(1.8*arr[2])-(4.7*arr[1])+655:.2f}")
    else:
        print(f"{(13.7*arr[3])+(5.0*arr[2])-(6.8*arr[1])+66:.2f}")
