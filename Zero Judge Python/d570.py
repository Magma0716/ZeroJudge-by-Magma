import sys

i = sys.stdin.readline()
a=[str(i)[0:len(i)-j] for j in range(len(i))]
sys.stdout.write('\n'.join(a[1:])+'\n')