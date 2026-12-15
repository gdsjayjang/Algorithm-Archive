length, repeat = map(int, input().split())

L = [idx for idx in range(1,length+1)]

for _ in range(repeat):
    i, j = map(int, input().split())
    L[i-1:j] = (L[i-1:j])[::-1]

print(*L)