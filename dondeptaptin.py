n, q = map(int, input().split())
dict = {}
for i in range(n):
    s = input().strip()
    for char in set(s):
        if char not in dict:
            dict[char] = set()
        dict[char].add(i)
res = set(range(n))
for _ in range(q):
    c = input().strip()
    if c in dict:
        res -= dict[c]
    print(len(res))