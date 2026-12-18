#!/usr/bin/env python3
"""Futoshiki solver: bitmask candidates + MRV branching + bounds propagation.

Input (stdin, or every /input/<id>.in file when that directory has inputs):
    T
    per puzzle: "N K", then N rows of givens (0 = empty),
    then K lines "r1 c1 r2 c2" meaning grid[r1][c1] < grid[r2][c2].
Output: per puzzle N lines of space-separated values, grids back to back
(no blank lines). With /input files, each answer goes to /output/<id>.out.
"""
import os
import sys

sys.setrecursionlimit(10000)


def solve_one(n, givens, ineqs):
    """Return the solved grid as a flat list, or None if unsatisfiable."""
    cells = n * n
    full = (1 << n) - 1  # bit v-1 set <=> value v still possible
    cand = [full] * cells
    for i, g in enumerate(givens):
        if g:
            cand[i] = 1 << (g - 1)

    # Row/column peers of every cell, precomputed once per puzzle size.
    peers = []
    for r in range(n):
        for c in range(n):
            ps = [r * n + cc for cc in range(n) if cc != c]
            ps += [rr * n + c for rr in range(n) if rr != r]
            peers.append(ps)

    # For inequality a < b: a cannot hold values >= max(b),
    # b cannot hold values <= min(a). Precompute masks per bound.
    lt_mask = [0] * (n + 2)  # lt_mask[m] = bits of values < m
    gt_mask = [0] * (n + 2)  # gt_mask[m] = bits of values > m
    for m in range(n + 2):
        lt_mask[m] = (1 << max(m - 1, 0)) - 1
        gt_mask[m] = full & ~((1 << m) - 1)

    def propagate(cand):
        """Narrow candidates in place; return False on contradiction."""
        changed = True
        while changed:
            changed = False
            for i in range(cells):
                ci = cand[i]
                if ci == 0:
                    return False
                if ci & (ci - 1) == 0:  # singleton: eliminate from peers
                    for p in peers[i]:
                        if cand[p] & ci:
                            cand[p] &= ~ci
                            if cand[p] == 0:
                                return False
                            changed = True
            for a, b in ineqs:
                ca, cb = cand[a], cand[b]
                max_b = cb.bit_length()          # largest value left for b
                min_a = (ca & -ca).bit_length()  # smallest value left for a
                na = ca & lt_mask[max_b]
                nb = cb & gt_mask[min_a]
                if na != ca:
                    if na == 0:
                        return False
                    cand[a] = na
                    changed = True
                if nb != cb:
                    if nb == 0:
                        return False
                    cand[b] = nb
                    changed = True
        return True

    def search(cand):
        if not propagate(cand):
            return None
        # MRV: branch on the undecided cell with fewest candidates.
        best, best_bits = -1, n + 1
        for i in range(cells):
            bits = cand[i].bit_count()
            if 1 < bits < best_bits:
                best, best_bits = i, bits
                if bits == 2:
                    break
        if best == -1:
            return [c.bit_length() for c in cand]  # all singletons
        rest = cand[best]
        while rest:
            bit = rest & -rest
            rest ^= bit
            nxt = cand[:]
            nxt[best] = bit
            got = search(nxt)
            if got is not None:
                return got
        return None

    return search(cand)


def solve_text(text):
    nums = list(map(int, text.split()))
    if not nums:
        return ""
    pos = 0
    t = nums[pos]
    pos += 1
    out_lines = []
    for _ in range(t):
        n, k = nums[pos], nums[pos + 1]
        pos += 2
        givens = nums[pos:pos + n * n]
        pos += n * n
        ineqs = []
        for _ in range(k):
            r1, c1, r2, c2 = nums[pos:pos + 4]
            pos += 4
            ineqs.append((r1 * n + c1, r2 * n + c2))
        grid = solve_one(n, givens, ineqs)
        for r in range(n):
            out_lines.append(" ".join(map(str, grid[r * n:(r + 1) * n])))
    return "\n".join(out_lines) + "\n"


def main():
    in_dir, out_dir = "/input", "/output"
    inputs = []
    if os.path.isdir(in_dir):
        inputs = sorted(f for f in os.listdir(in_dir) if f.endswith(".in"))
    if inputs:
        os.makedirs(out_dir, exist_ok=True)
        for name in inputs:
            with open(os.path.join(in_dir, name), "r", encoding="utf-8") as fh:
                answer = solve_text(fh.read())
            out_path = os.path.join(out_dir, name[:-3] + ".out")
            with open(out_path, "w", encoding="utf-8") as fh:
                fh.write(answer)
            try:
                os.chmod(out_path, 0o644)
            except PermissionError:
                pass
    else:
        sys.stdout.write(solve_text(sys.stdin.read()))


if __name__ == "__main__":
    main()
