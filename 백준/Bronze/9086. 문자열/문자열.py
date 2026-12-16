n = int(input())
L = [input() for _ in range(n)]

for i in range(len(L)):
    print(L[i][0]+L[i][-1])
