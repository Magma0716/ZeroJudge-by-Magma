n, m = map(int,input().split())
print(n, m)

arr = []
for _ in range(n):
    arr.append(int(input()))

arr = sorted(arr, key=lambda x : (
    x%m if x >= 0 else -(abs(x)%m), 
    x%2 == 0, 
    -x if x%2 == 1 else x
))
print('\n'.join([str(i) for i in arr]))

input()
print('0 0')