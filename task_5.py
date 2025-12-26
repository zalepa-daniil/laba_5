n, k = map(int, input().split())
pins = ['I'] * (n + 1)

for _ in range(k):
    m, h = map(int, input().split())
    for i in range(m, h + 1):
        pins[i] = '.'

print("".join(pins[1:]))

