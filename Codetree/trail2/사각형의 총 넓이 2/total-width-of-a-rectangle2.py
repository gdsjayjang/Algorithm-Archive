n = int(input())
x1, y1, x2, y2 = [], [], [], []
for _ in range(n):
    a, b, c, d = map(int, input().split())
    x1.append(a)
    y1.append(b)
    x2.append(c)
    y2.append(d)

# Please write your code here.
arr = [
    [1] * 200 for _ in range(200)
]
for i in range(n):
    x1[i] += 100
    x2[i] += 100
    y1[i] += 100
    y2[i] += 100
                
for r in range(n):
    for i in range(y1[r], y2[r]):
        for j in range(x1[r], x2[r]):
            # print(i, j)
            arr[i][j] *= 0

res = 0
for i in range(200):
    for j in range(200):
        if arr[i][j] == 0:
            res += 1
print(res)