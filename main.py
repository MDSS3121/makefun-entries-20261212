import os, glob, heapq

def solve(data):
    it = iter(data.split())
    try:
        n = int(next(it)); m = int(next(it))
    except StopIteration:
        return ""
    g = [[] for _ in range(n)]
    for _ in range(m):
        u = int(next(it)) - 1; v = int(next(it)) - 1; w = int(next(it))
        g[u].append((v, w)); g[v].append((u, w))
    s = int(next(it)) - 1; t = int(next(it)) - 1
    INF = 10**30
    d = [INF] * n; d[s] = 0; pq = [(0, s)]
    while pq:
        du, u = heapq.heappop(pq)
        if du != d[u]:
            continue
        for v, w in g[u]:
            nd = du + w
            if nd < d[v]:
                d[v] = nd; heapq.heappush(pq, (nd, v))
    return " ".join("-1" if x == INF else str(x) for x in d)

def main():
    files = []
    for pat in ("/input/*.in", "input/*.in", "*.in"):
        files = sorted(glob.glob(pat))
        if files:
            break
    for f in files:
        outdir = "/output" if f.startswith("/input/") else "output"
        os.makedirs(outdir, exist_ok=True)
        name = os.path.splitext(os.path.basename(f))[0] + ".out"
        with open(f, "rb") as fh:
            data = fh.read()
        with open(os.path.join(outdir, name), "w") as fh:
            fh.write(solve(data))

if __name__ == "__main__":
    main()
