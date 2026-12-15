div = set()
for _ in range(10):
    num = int(input()) % 42
    div.add(num)

result = set(div)
print(len(result))