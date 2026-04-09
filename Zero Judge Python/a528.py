try:
    while True:
        a=int(input())
        
        arr=[]
        for i in range(a):
            arr.append(int(input()))
        
        arr.sort()
        
        for i in arr:
            print(i,end="\n")
except EOFError:
    pass