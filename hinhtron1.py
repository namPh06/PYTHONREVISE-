import sys, math

def solve():
    data = list(map(int, sys.stdin.read().strip().split()))
    it = iter(data)
    try:
        T = next(it)
    except StopIteration:
        return
    eps = 1e-9
    out_lines = []
    for _ in range(T):
        N = next(it)
        K = next(it)
        pts = []
        for i in range(N):
            x = next(it); y = next(it)
            pts.append((x, y))
        found = False
        # iterate triples
        for a in range(N):
            x1,y1 = pts[a]
            for b in range(a+1, N):
                x2,y2 = pts[b]
                for c in range(b+1, N):
                    x3,y3 = pts[c]
                    # determinant 2*area
                    d = 2.0 * (x1*(y2-y3) + x2*(y3-y1) + x3*(y1-y2))
                    if abs(d) < eps:
                        # collinear or nearly; skip
                        continue
                    # circumcenter (ux,uy)
                    s1 = x1*x1 + y1*y1
                    s2 = x2*x2 + y2*y2
                    s3 = x3*x3 + y3*y3
                    ux = (s1*(y2-y3) + s2*(y3-y1) + s3*(y1-y2)) / d
                    uy = (s1*(x3-x2) + s2*(x1-x3) + s3*(x2-x1)) / d
                    r2 = (ux - x1)*(ux - x1) + (uy - y1)*(uy - y1)
                    cnt = 0
                    # count points strictly inside (dist2 < r2 - eps)
                    for (px,py) in pts:
                        dx = px - ux
                        dy = py - uy
                        dist2 = dx*dx + dy*dy
                        if dist2 < r2 - eps:
                            cnt += 1
                            # small micro-optimization: if cnt > K and K small we could break,
                            # but K can be up to 100; still helpful:
                            # if cnt > K: break
                    if cnt == K:
                        found = True
                        break
                if found:
                    break
            if found:
                break
        out_lines.append("YES" if found else "NO")
    sys.stdout.write("\n".join(out_lines))

if __name__ == "__main__":
    solve()
