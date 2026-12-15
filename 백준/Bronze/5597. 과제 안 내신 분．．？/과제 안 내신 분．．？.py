L = [0] * 30

for idx in range(28):
    n = int(input())
    L[n-1] = n

for idx in range(len(L)):
    if L[idx] == 0:
        print(idx+1)
