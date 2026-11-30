#!/usr/bin/env python3
"""Test Schoenfeld's explicit bound against psi(x) from a sieve.

    |psi(x) - x| < sqrt(x) * log(x)**2 / (8*pi)   for all x >= 73.2

psi(x) = sum of log(p) over prime powers p**k <= x. Sieve to N, build a prefix
sum over prime powers, then test every integer x in range and report the
tightest cases. psi is a step function, so psi(73.2) = psi(73).

Usage:  python3 check_bound.py [N]     (default N = 200000)
"""

import math
import sys

START = 73.2
SHOWN = (START, 100, 1_000, 10_000, 100_000, 200_000)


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


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 200_000
    psi = psi_table(n)

    def diff_at(x):            # psi is constant between prime powers
        return abs(psi[int(x)] - x)

    # integer points from ceil(START) upward, plus the fractional threshold
    points = [float(x) for x in range(math.ceil(START), n + 1)]
    if n >= math.ceil(START):
        points.insert(0, START)

    failures = [x for x in points if diff_at(x) >= bound(x)]
    tightest = sorted(points, key=lambda x: diff_at(x) / bound(x), reverse=True)

    print(f"tested x in [{START}, {n}], {len(points)} points")
    print(f"counterexamples: {len(failures)}")
    if failures:
        print(f"first ten: {failures[:10]}")

    print("\ntightest points, |psi(x) - x| against the bound:")
    print(f"{'x':>10} {'|psi(x) - x|':>14} {'bound':>12} {'ratio':>8}")
    for x in tightest[:12]:
        print(f"{x:>10.1f} {diff_at(x):>14.2f} {bound(x):>12.2f}"
              f" {diff_at(x) / bound(x):>8.4f}")

    print("\nrows quoted on the page:")
    for x in SHOWN:
        if x <= n:
            print(f"{x:>10.1f} {diff_at(x):>14.2f} {bound(x):>12.2f}"
                  f" {'holds' if diff_at(x) < bound(x) else 'FAILS'}")


if __name__ == "__main__":
    main()
