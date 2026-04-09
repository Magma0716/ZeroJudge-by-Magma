'''
ans = []
count = 0
for i in range(0,len(nums),1):
    for j in range(0,len(nums),1):
        if((nums[i] + nums[j]) == target and (i != j) and count==0):
            ans.append(i)
            ans.append(j)
            count = 1
return ans
'''