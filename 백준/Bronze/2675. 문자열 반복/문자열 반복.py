T = int(input())
for _ in range(T):
  R, P = input().split()
  for idx in range(len(P)):
    print(P[idx]*int(R), end = '')
  print()