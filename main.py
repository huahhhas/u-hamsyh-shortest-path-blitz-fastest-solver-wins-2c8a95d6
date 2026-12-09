import os
from heapq import heappush, heappop

def main():
    inp = os.listdir('/input')
    name = None
    for f in inp:
        if f.endswith('.in'):
            name = f
            break
    with open('/input/' + name, 'rb') as fh:
        data = fh.read()
    a = list(map(int, data.split()))
    p = 0
    n = a[p]; m = a[p + 1]; q = a[p + 2]; p += 3
    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = a[p]; v = a[p + 1]; w = a[p + 2]; p += 3
        adj[u].append((v, w))
    by_src = {}
    for i in range(q):
        s = a[p]; t = a[p + 1]; p += 2
        lst = by_src.get(s)
        if lst is None:
            by_src[s] = [(t, i)]
        else:
            lst.append((t, i))
    ans = [-1] * q
    dist = [0] * n
    seen = [0] * n
    run = 0
    heappush_l = heappush
    heappop_l = heappop
    for s, qlist in by_src.items():
        targets = {}
        for t, i in qlist:
            lst = targets.get(t)
            if lst is None:
                targets[t] = [i]
            else:
                lst.append(i)
        run += 1
        remaining = len(targets)
        lst = targets.get(s)
        if lst is not None:
            for i in lst:
                ans[i] = 0
            remaining -= 1
            if remaining == 0:
                continue
        seen[s] = run
        dist[s] = 0
        heap = [(0, s)]
        while heap and remaining:
            d, u = heappop_l(heap)
            # stale iff dist[u] changed since this entry was pushed:
            # entries are pushed only after seen[v] is set for this run,
            # and a re-push always carries a strictly smaller d.
            if d != dist[u]:
                continue
            lst = targets.get(u)
            if lst is not None:
                for i in lst:
                    ans[i] = d
                remaining -= 1
                if remaining == 0:
                    break
            du = d
            for v, w in adj[u]:
                nd = du + w
                if seen[v] != run or nd < dist[v]:
                    seen[v] = run
                    dist[v] = nd
                    heappush_l(heap, (nd, v))
    os.makedirs('/output', exist_ok=True)
    with open('/output/' + name[:-3] + '.out', 'w') as fh:
        fh.write('\n'.join(map(str, ans)) + '\n')

main()
