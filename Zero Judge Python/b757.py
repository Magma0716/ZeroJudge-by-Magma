from math import floor

r = float(input())
ans = (r*9)/5 + 32
if ans == floor(ans):
    print(int(ans))
else:
    if len(str(int(ans)))==2:
        print(round(ans,4))
    elif len(str(int(ans)))==3:
        print(round(ans,3))
    else:
        print(ans)