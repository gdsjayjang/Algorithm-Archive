N, M = map(int, input().split())
L = [0 for i in range(N)]

for idx in range(M):
    i, j, k = map(int, input().split())
    for idxx in range(i-1,j):
        L[idxx] = k

for i in L:
    print(i, end = ' ')