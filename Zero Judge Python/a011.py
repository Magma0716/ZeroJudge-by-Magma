import re
import sys

for i in sys.stdin:
    ans = re.findall(r'[A-Za-z]+', i)
    print(len(ans))