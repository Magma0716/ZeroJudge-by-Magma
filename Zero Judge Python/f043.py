a,b = map(int,input().split())

if a==b:
    b-=3
    
if a-b>b:
    print(f"{b}+{a-b}={a}")
else:
    print(f"{a-b}+{b}={a}")