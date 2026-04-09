for i in range(int(input())):
    N = int(input())
    x1 = bin(N)[2::]
    b1 = x1.count('1')
    x2 = bin(int(str(N),16))[2::]
    b2 = x2.count('1')
    print(b1, b2)