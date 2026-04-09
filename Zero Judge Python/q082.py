a=int(input())
if a%2==0:
    print("不能")
else:
    print("能")
    b,c=map(int,input().split())
    print(b**a+c**a)    