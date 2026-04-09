a=list(input())
for i in range(len(a)):
    if i!=0 and i!=len(a)-1:
        a[i] = '_'
print(''.join(a))