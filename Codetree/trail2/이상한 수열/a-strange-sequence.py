N = int(input())

# Please write your code here.
def func(N):
    if N == 1:
        return 1
    if N == 2:
        return 2
    if N >= 3:
        return func(N//3) + func(N-1)

res = func(N)
print(res)