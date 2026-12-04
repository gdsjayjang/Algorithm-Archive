n = int(input())

# Please write your code here.
def func(n):
    if n == 1:
        return 0
    elif n % 2 == 0:
        return 1 + func(n//2)
    elif n % 2 == 1:
        return 1 + func(n*3+1)

res = func(n)
print(res)