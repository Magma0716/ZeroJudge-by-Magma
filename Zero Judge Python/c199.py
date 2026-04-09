a = list(map(int,input().split()))
new = []

# remove same elements, if no remove first and last
pre = None
for i in a:
    if i != pre:
        new.append(i)
    pre = i

# start Hiking
top=0
for i in range(1,len(new)-1):
    if new[i-1]<new[i] and new[i]>new[i+1]:
        top+=1
print(top)