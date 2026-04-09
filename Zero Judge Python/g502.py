a = input().split("+")
s=0
for i in a:
    b=list(map(int,i.split("*")))
    c=1
    for j in b: 
        c*=j
    s+=c
    
if(len(str(s))>5):
    print(s%100000)
else:
    print(s)