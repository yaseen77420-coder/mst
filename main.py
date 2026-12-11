#!/usr/bin/env python3
"""Minimum Spanning Tree Blitz: fastest solver (make.fun).

Reads the single case file in /input/<id>.in and writes the MST total
weight (or -1 if disconnected) to /output/<id>.out. Python 3.13,
standard library only.

Method: Kruskal's algorithm — sort the edges by weight, then take an edge
only when it joins two different components (union-find with path
halving and union by size). All weights are exact Python integers, so
totals past 2**63 stay exact. Self-loops are skipped naturally (both ends
already share a root) and parallel edges are all considered, so the
lightest copy wins.
"""

import os


def main(input_dir="/input", output_dir="/output"):
    names = os.listdir(input_dir)
    in_name = None
    for name in names:
        if name.endswith(".in"):
            in_name = name
            break
    # The rules guarantee the only file in /input is the case file, so the
    # loop above always finds it; no fallback is needed.
    in_path = os.path.join(input_dir, in_name)
    with open(in_path, "rb") as f:
        nums = list(map(int, f.read().split()))
    n = nums[0]
    m = nums[1]

    if n == 1:
        ans = 0
    elif m == 0:
        ans = -1
    else:
        # Edges as (weight, u, v) triples, built in C via zip over slices:
        # nums layout is n, m, then u, v, w per edge.
        edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
        edges.sort()

        parent = list(range(n))
        size = [1] * n
        # Short locals for the hot loop: binding the lists once avoids
        # re-resolving the names on every find/union step.
        par = parent
        sz = size
        total = 0
        taken = 0
        need = n - 1
        for w, u, v in edges:
            # Find root of u, with path halving.
            while par[u] != u:
                par[u] = par[par[u]]
                u = par[u]
            ru = u
            # Find root of v, with path halving.
            while par[v] != v:
                par[v] = par[par[v]]
                v = par[v]
            if ru != v:
                # Union by size: attach the smaller tree under the larger.
                if sz[ru] < sz[v]:
                    ru, v = v, ru
                par[v] = ru
                sz[ru] += sz[v]
                total += w
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1

    os.makedirs(output_dir, exist_ok=True)
    out_name = in_name[:-3] + ".out" if in_name.endswith(".in") else in_name + ".out"
    out_path = os.path.join(output_dir, out_name)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(str(ans))
        f.write("\n")


if __name__ == "__main__":
    main()
