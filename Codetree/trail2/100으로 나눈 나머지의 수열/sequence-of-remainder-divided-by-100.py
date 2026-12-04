N = int(input())

# Please write your code here.
def func(N):
    if N == 1:
        return 2
    elif N == 2:
        return 4
    else:
        return (func(N-2) * func(N-1)) % 100


res = func(N)
print(res)