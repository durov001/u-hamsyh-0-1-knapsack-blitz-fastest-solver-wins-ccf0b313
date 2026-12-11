import os
from bisect import bisect_right

CAP = 2000000


def dp_cap(items, W):
    dp = [0] * (W + 1)
    L = W + 1
    for w, v in items:
        dp[w:] = [a if a >= b else b for a, b in zip(dp[w:], map(v.__add__, dp[:L - w]))]
    return dp[W]


def dp_val(items, W, V):
    INF = 1 << 62
    dp = [INF] * (V + 1)
    dp[0] = 0
    L = V + 1
    for w, v in items:
        dp[v:] = [a if a <= b else b for a, b in zip(dp[v:], map(w.__add__, dp[:L - v]))]
    for x in range(V, -1, -1):
        if dp[x] <= W:
            return x
    return 0


def mitm(items, W):
    h = len(items) // 2
    left = [(0, 0)]
    for w, v in items[:h]:
        left += [(a + w, b + v) for a, b in left]
    right = [(0, 0)]
    for w, v in items[h:]:
        right += [(a + w, b + v) for a, b in right]
    right.sort()
    rw = []
    rv = []
    best = -1
    for w, v in right:
        if v > best:
            best = v
            rw.append(w)
            rv.append(v)
    ans = 0
    for w, v in left:
        if w > W:
            continue
        i = bisect_right(rw, W - w) - 1
        if i >= 0:
            t = v + rv[i]
            if t > ans:
                ans = t
    return ans


def pareto(items, W):
    pairs = [(0, 0)]
    for w, v in items:
        new = [(a + w, b + v) for a, b in pairs if a + w <= W]
        merged = sorted(pairs + new)
        pr = []
        best = -1
        for a, b in merged:
            if b > best:
                best = b
                pr.append((a, b))
        pairs = pr
    return pairs[-1][1] if pairs else 0


def solve_case(items, W):
    n = len(items)
    if n == 0:
        return 0
    sw = 0
    sv = 0
    for w, v in items:
        sw += w
        sv += v
    if sw <= W:
        return sv
    cc = n * (W + 1) if n * W <= CAP else None
    cv = n * (sv + 1) if n * sv <= CAP else None
    cm = (1 << (n // 2 + 1)) if n <= 34 else None
    # Cheapest exact method wins: DP over capacities, DP over values,
    # meet-in-the-middle, else the Pareto frontier (never reached per spec).
    if cc is not None and (cv is None or cc <= cv) and (cm is None or cc <= cm):
        return dp_cap(items, W)
    if cv is not None and (cm is None or cv <= cm):
        return dp_val(items, W, sv)
    if cm is not None:
        return mitm(items, W)
    return pareto(items, W)


def main():
    names = [n for n in os.listdir("/input") if n.endswith(".in")]
    names.sort()
    name = names[0]
    nums = list(map(int, open("/input/" + name, "rb").read().split()))
    t = nums[0]
    p = 1
    out = []
    for _ in range(t):
        n = nums[p]
        W = nums[p + 1]
        p += 2
        items = []
        for _ in range(n):
            w = nums[p]
            v = nums[p + 1]
            p += 2
            if w <= W and v > 0:
                items.append((w, v))
        out.append(str(solve_case(items, W)))
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + name[:-3] + ".out", "w") as f:
        f.write("\n".join(out))
        f.write("\n")


main()
