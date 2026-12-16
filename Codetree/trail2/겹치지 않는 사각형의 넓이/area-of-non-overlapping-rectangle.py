x1 = [0] * 3
y1 = [0] * 3
x2 = [0] * 3
y2 = [0] * 3

x1[0], y1[0], x2[0], y2[0] = map(int, input().split())
x1[1], y1[1], x2[1], y2[1] = map(int, input().split())
x1[2], y1[2], x2[2], y2[2] = map(int, input().split())

# Please write your code here.
OFFSET = 1000
SIZE = 2000
grid = [
    [0] * SIZE for _ in range(SIZE)
]

for i in range(3):
    x1[i] = x1[i] + OFFSET
    y1[i] = y1[i] + OFFSET
    x2[i] = x2[i] + OFFSET
    y2[i] = y2[i] + OFFSET

# 두 직사각형에 대해 1로 표시
for repeat in range(2):
    for i in range(y1[repeat], y2[repeat]):
        for j in range(x1[repeat], x2[repeat]):
            grid[i][j] = 1

# 겹치면 * 0
for i in range(y1[2], y2[2]):
    for j in range(x1[2], x2[2]):
        grid[i][j] *= 0

res = 0
for row in grid:
    res += sum(row)

print(res)