#!/usr/bin/env python3
"""Test Schoenfeld's explicit bound against psi(x) from a sieve.

    |psi(x) - x| < sqrt(x) * log(x)**2 / (8*pi)   for all x >= 73.2

psi(x) = sum of log(p) over prime powers p**k <= x. Sieve to N, build a prefix
sum over prime powers, then examine the whole range and report the tightest
points.

Two things it gets right that a naive version does not.

First, psi is a step function: it jumps at prime powers and is constant in
between. The supremum of |psi(x) - x| over a step is not at an integer in
general. On [n, n+1) it is at whichever endpoint is farther from psi(n), and the
bound is increasing, so the worst ratio is at the right endpoint. Sampling
integers alone reports x = 96 at 0.804 of the bound when the true supremum is
x -> 97- at 0.918.

Second, below 73.2 the inequality does not fail once and stay failed. It fails
on ten intervals and holds between them, the last being [58.493855654839, 59).
So the sharp threshold is 59, and the supremum of the failure set is a
right-hand endpoint, not the left edge of the last interval.

Usage:  python3 check_bound.py [N]     (default N = 1000000)
"""

import math
import sys

START = 73.2
SHOWN = (START, 100, 1_000, 10_000, 100_000, 1_000_000)


def psi_table(n):
    """psi(0..n), built from a sieve of smallest prime factors."""
    spf = list(range(n + 1))
    i = 2
    while i * i <= n:
        if spf[i] == i:
            for j in range(i * i, n + 1, i):
                if spf[j] == j:
                    spf[j] = i
        i += 1

    psi = [0.0] * (n + 1)
    for m in range(2, n + 1):
        q, p = m, spf[m]
        while q % p == 0:      # strip the prime factor
            q //= p
        if q == 1:             # m is p**k, so it contributes log p
            psi[m] = math.log(p)
        psi[m] += psi[m - 1]
    return psi


def bound(x):
    return math.sqrt(x) * math.log(x) ** 2 / (8.0 * math.pi)


def failing_block(psi, n):
    """Sub-interval of the step [n, n+1) where the inequality fails, or None.

    psi(x) is the constant psi[n] on this step, so the test is
    |psi[n] - x| >= bound(x) with bound increasing. That can fail on the
    left of x = psi[n], on the right, on all of it, or neither.
    """
    v = psi[n]
    if n < 2:
        return (float(n), n + 1.0)
    left = n - v >= bound(n)                       # fails at the left end?
    right = (n + 1) - v >= bound((n + 1) - 1e-12)  # fails at the right end?
    if not left and not right:
        return None
    if left and right:
        return (float(n), n + 1.0)

    lo, hi = (n if right else 0.0), ((n + 1) if right else n)
    if right:                                      # bisect for the left edge
        a, b = float(n), n + 1.0
        for _ in range(80):
            mid = (a + b) / 2
            if mid - v >= bound(mid):
                b = mid
            else:
                a = mid
        return (b, n + 1.0)
    a, b = float(n), n + 1.0                       # bisect for the right edge
    for _ in range(80):
        mid = (a + b) / 2
        if abs(v - mid) >= bound(mid):
            a = mid
        else:
            b = mid
    return (float(n), a)


def failure_blocks(psi, upto):
    """Merged failing intervals of x in [2, upto). The failure set is not one interval."""
    blocks = []
    for n in range(2, min(upto, len(psi) - 1)):
        r = failing_block(psi, n)
        if r is None:
            continue
        if blocks and abs(r[0] - blocks[-1][1]) < 1e-9:
            blocks[-1][1] = r[1]
        else:
            blocks.append([r[0], r[1]])
    return blocks


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 1_000_000
    psi = psi_table(n)

    def diff_at(x):            # psi is constant on [floor(x), floor(x)+1)
        return abs(psi[int(x)] - x)

    # First step: the integer points, plus the fractional threshold.
    points = [float(x) for x in range(math.ceil(START), n + 1)]
    points.append(START)
    integer_failures = [x for x in points if diff_at(x) >= bound(x)]

    # Second step: the right endpoint of every step, which is where the
    # supremum of |psi(x) - x| actually lives.
    worst_ratio, worst_x = 0.0, None
    step_failures = []
    for m in range(math.ceil(START), n):
        x = m + 1
        e = abs(psi[m] - x)
        b = bound(x)
        if e >= b:
            step_failures.append(x)
        if e / b > worst_ratio:
            worst_ratio, worst_x = e / b, x

    print(f"tested x in [{START}, {n}]")
    print(f"  integers only: {len(points)} points, {len(integer_failures)} counterexamples")
    print(f"  with step endpoints: {len(step_failures)} counterexamples")
    if step_failures:
        print(f"  first ten: {step_failures[:10]}")

    blocks = failure_blocks(psi, min(n, 100))
    print(f"\nbelow {START} the inequality does not fail once, it fails on {len(blocks)} intervals:")
    for a, b in blocks:
        print(f"  [{a:.12f}, {b:g})")
    if blocks:
        print(f"  supremum of the failure set: {max(b for a, b in blocks):g}"
              f"   (Schoenfeld's threshold is {START}, "
              f"{(START / max(b for a, b in blocks) - 1) * 100:.0f}% higher)")

    print(f"\ntightest point: x -> {worst_x}-, "
          f"|psi(x) - x| = {abs(psi[worst_x - 1] - worst_x):.2f}, "
          f"bound = {bound(worst_x):.2f}, ratio = {worst_ratio:.4f}")

    print("\nrows quoted on the page:")
    print(f"{'x':>10} {'|psi(x) - x|':>14} {'bound':>12}   holds")
    for x in SHOWN:
        if x <= n:
            e, b = diff_at(x), bound(x)
            print(f"{x:>10.1f} {e:>14.2f} {b:>12.2f}   {'yes' if e < b else 'FAILS'}")


if __name__ == "__main__":
    main()
