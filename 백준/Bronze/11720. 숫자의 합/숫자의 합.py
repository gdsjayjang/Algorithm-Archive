N = int(input())
number = input()

L = [idx for idx in number]

sum = 0
for idx in range(len(L)):
    sum += int(L[idx])

print(sum)