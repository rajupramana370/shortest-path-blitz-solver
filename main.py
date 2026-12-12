#!/usr/bin/env python3
"""Shortest Path Blitz solver.

Reads one case from /input/<id>.in and writes answers to
/output/<id>.out (stdin/stdout are not used by the grader).
For local testing, `python3 main.py <in> <out>` works as a fallback.

Input:  N M Q, then M directed edges "u v w" (0 <= w <= 10^12),
        then Q queries "s t". Nodes are 0-based.
Output: Q lines, the exact shortest distance (arbitrary precision)
        or -1 when t is unreachable from s. s == t answers 0.

Method: queries are grouped by source (duplicate targets merged),
then one heapq Dijkstra run per distinct source answers every query
from that source. Self-loops are dropped while building the graph
(non-negative weights mean they can never improve a path).
"""

import heapq
import os
import sys

INF = 1 << 62


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    n, m, q = nums[0], nums[1], nums[2]
    adj = [[] for _ in range(n)]
    i = 3
    for _ in range(m):
        u = nums[i]
        v = nums[i + 1]
        w = nums[i + 2]
        i += 3
        if u != v:
            adj[u].append((v, w))

    ans = [0] * q
    # source -> {target: [query indices]}
    groups = {}
    for qi in range(q):
        s = nums[i]
        t = nums[i + 1]
        i += 2
        if s == t:
            ans[qi] = 0
        else:
            g = groups.get(s)
            if g is None:
                groups[s] = {t: [qi]}
            else:
                lst = g.get(t)
                if lst is None:
                    g[t] = [qi]
                else:
                    lst.append(qi)

    heappush = heapq.heappush
    heappop = heapq.heappop
    # One distance array reused for every source: nodes whose distance
    # was set are recorded in `touched` and reset afterwards, so a
    # source with small reach never pays an O(N) refill. Each run also
    # stops the moment its last remaining target is settled instead of
    # draining the whole reachable component.
    dist = [INF] * n
    for s, targets in groups.items():
        remaining = set(targets)
        touched = [s]
        dist[s] = 0
        heap = [(0, s)]
        while heap:
            d, u = heappop(heap)
            if d != dist[u]:
                continue
            if u in remaining:
                remaining.discard(u)
                if not remaining:
                    break
            for v, w in adj[u]:
                nd = d + w
                dv = dist[v]
                if nd < dv:
                    if dv == INF:
                        touched.append(v)
                    dist[v] = nd
                    heappush(heap, (nd, v))
        for t, idxs in targets.items():
            d = dist[t]
            if d == INF:
                d = -1
            for qi in idxs:
                ans[qi] = d
        for v in touched:
            dist[v] = INF

    if q == 0:
        return b""
    return ("\n".join(map(str, ans)) + "\n").encode()


def main():
    if len(sys.argv) >= 3:
        with open(sys.argv[1], "rb") as f:
            data = f.read()
        out = solve(data)
        with open(sys.argv[2], "wb") as f:
            f.write(out)
        return
    names = [name for name in os.listdir("/input") if name.endswith(".in")]
    name = names[0]
    with open(os.path.join("/input", name), "rb") as f:
        data = f.read()
    out = solve(data)
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", name[:-3] + ".out"), "wb") as f:
        f.write(out)


if __name__ == "__main__":
    main()
