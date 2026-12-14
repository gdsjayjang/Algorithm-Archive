a, b = map(int, input().split())
if b>=45: print(a, b-45)
else: print(a-1 if a !=0 else 23, 60+b-45)
