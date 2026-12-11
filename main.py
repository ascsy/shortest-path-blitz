#!/usr/bin/env python3
"""Shortest Path Blitz solver (make.fun).

Reads one case from /input/<id>.in and writes its answers to
/output/<id>.out. The case: first line N M Q, then M directed edges
"u v w" (non-negative integer weights), then Q queries "s t". For
every query the answer is the exact minimum total weight of a
directed path from s to t, or -1 when t is unreachable (0 when s==t).

Algorithm: Dijkstra with a binary heap, once per distinct query
source, stopping as soon as that source's targets are all settled.
Queries are grouped by source first, so repeated pairs and repeated
sources cost nothing extra. The distance array is allocated once and
reset only over the nodes a run actually touched, which keeps the
many-sources cases cheap. Exact integer arithmetic throughout
(weights reach 10^12 and path totals pass 2**53), standard library
only, no network.
"""
import os
from heapq import heappush, heappop

INF = 1 << 62


def main():
    in_dir = "/input"
    name = None
    for f in os.listdir(in_dir):
        if f.endswith(".in"):
            name = f
            break
    if name is None:
        name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        nums = list(map(int, fh.read().split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    adj = [[] for _ in range(n)]
    it = iter(nums[3:3 + 3 * m])
    for u, v, w in zip(it, it, it):
        adj[u].append((v, w))

    ans = [None] * q
    by_src = {}
    it = iter(nums[3 + 3 * m:])
    for qi, (s, t) in enumerate(zip(it, it)):
        if s == t:
            ans[qi] = "0"
        else:
            d = by_src.get(s)
            if d is None:
                by_src[s] = {t: [qi]}
            else:
                lst = d.get(t)
                if lst is None:
                    d[t] = [qi]
                else:
                    lst.append(qi)

    dist = [INF] * n
    touched = []
    push = heappush
    pop = heappop
    for s, targets in by_src.items():
        out_s = adj[s]
        if not out_s:
            for lst in targets.values():
                for qi in lst:
                    ans[qi] = "-1"
            continue
        need = targets
        pending = len(need)
        dist[s] = 0
        touched.append(s)
        heap = [(0, s)]
        while heap and pending:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            lst = need.pop(u, None)
            if lst is not None:
                ds = str(d)
                for qi in lst:
                    ans[qi] = ds
                pending -= 1
                if not pending:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    if dist[v] == INF:
                        touched.append(v)
                    dist[v] = nd
                    push(heap, (nd, v))
        if pending:
            for lst in need.values():
                for qi in lst:
                    ans[qi] = "-1"
        for v in touched:
            dist[v] = INF
        del touched[:]

    out_id = name[:-3] if name.endswith(".in") else name
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", out_id + ".out"), "w") as fh:
        fh.write("\n".join(ans))
        fh.write("\n")


if __name__ == "__main__":
    main()
