t = int(input())
for _ in range(t):
    n, k = map(int, input().split())
    a = list(map(int, input().split()))

    prefix = 0
    mp = {0: 1}
    ans = 0

    for x in a:
        if x % 2 == 1:
            prefix += 1
        ans += mp.get(prefix - k, 0)
        mp[prefix] = mp.get(prefix, 0) + 1

    print(ans)
