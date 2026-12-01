#!/usr/bin/env python3
"""How close does the truth come to Ramare's (4/5)*sqrt(x) bound on psi(x)-x?

    |psi(x) - x| <= (4/5) * sqrt(x)     1500 <= x <= 10**10

the form of Ramare's constant used in the PNT+ development
(`PrimeNumberTheoremAnd`, PR #1804, eq. 3.2).

The constant is not a comfortable overshoot. Below 10**10 the largest value of
(psi(x) - x)/sqrt(x) is 0.790592755, at x = 110102617, which is 98.82% of 4/5.
On the other side, the largest (x - psi(x))/sqrt(x) is 0.750902444, just before
x = 36917099. This script finds both and re-checks the first exactly.

Why those points cannot be read off a table of psi at integers. psi is a step
function: constant on [c, c') between prime powers, jumping by log p at each
prime power. On such a step the ratio

    (psi(x) - x) / sqrt(x)

falls as x grows, because the numerator loses a little and the denominator
gains. So the maximum is at the left limit c+, the minimum at the right limit
c'-. Both records sit at one-sided limits. A loop over integers finds neither
and reports a ratio that is the maximum of nothing.

Usage:  python3 check_sharp.py            # to 10**10, the range of the theorem
        python3 check_sharp.py 1000000000 # to 10**9, about 25 seconds

Segmented, so memory stays small; the run to 10**10 takes about four minutes.
"""

import math
import sys
from array import array

PI = math.pi


def primes_upto(n):
    """All primes <= n as an array of ints (bytearray sieve, odd steps skipped)."""
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, math.isqrt(n) + 1):
        if sieve[i]:
            sieve[i * i :: i] = bytearray(len(range(i * i, n + 1, i)))
    return array("q", (i for i in range(2, n + 1) if sieve[i]))


def walk(xmax):
    """Yield (prime_power, log p) in increasing prime_power <= xmax."""
    # A segmented sieve keeps memory at sqrt(xmax) instead of xmax.
    seg = 1 << 22
    base = primes_upto(math.isqrt(xmax) + 1)
    yield 2, math.log(2)

    def odd_primes(lo, hi):
        """primes in [lo, hi] with lo odd; odd-only sieve (p = 2 must be skipped)"""
        alive = bytearray([1]) * ((hi - lo) // 2 + 1)
        for p in base:
            if p * p > hi:
                break
            if p == 2:
                continue
            s = max(((lo + p - 1) // p) * p, p * p)
            if s % 2 == 0:
                s += p
            if s > hi:
                continue
            alive[(s - lo) // 2 :: p] = bytearray(len(range(s, hi + 1, 2 * p)))
        return [lo + 2 * i for i, c in enumerate(alive) if c]

    lo = 3
    while lo <= xmax:
        hi = min(lo + 2 * seg - 1, xmax)
        steps = [(p, math.log(p)) for p in odd_primes(lo, hi)]
        for p in base:                      # p**k, k >= 2, landing inside the block
            pk = p * p
            while pk <= hi:
                if pk >= lo:
                    steps.append((pk, math.log(p)))
                pk *= p
        steps.sort()
        for x, inc in steps:
            yield x, inc
        lo += 2 * seg


def scan(xmax, start=1500):
    """Extrema of (psi(x) - x)/sqrt(x), which is not monotone in x.

    psi is constant on each step [c, c'), so on that step (psi - x)/sqrt(x)
    falls from its value at c+ to its value at c'-.  Hence

        max of (psi - x)/sqrt(x)  =  max over jumps of (psi(c+) - c)/sqrt(c)
        max of (x - psi)/sqrt(x)  =  max over steps of (c' - psi)/sqrt(c')

    so the upper record is read just after a jump and the lower record just
    before the next one.  Nothing here samples integers: a loop over integers
    finds neither endpoint.
    """
    psi = 0.0
    prev_x = 1.0
    up_r, up_x = -1e18, None      # max of (psi - x)/sqrt(x), at a left limit
    dn_r, dn_x = -1e18, None      # max of (x - psi)/sqrt(x), at a right limit
    for x, inc in walk(xmax):
        if x == prev_x:           # coincident prime powers, e.g. p**6
            psi += inc
            continue
        if x >= start:
            d = (x - psi) / math.sqrt(x)          # right end of this step
            if d > dn_r:
                dn_r, dn_x = d, x
        psi += inc                                # the jump at x
        if x >= start:
            d = (psi - x) / math.sqrt(x)          # left end of the next step
            if d > up_r:
                up_r, up_x = d, x
        prev_x = x
    return (up_r, up_x), (dn_r, dn_x)


def psi_at(x, primes):
    """psi(x) exactly: sum of log p over every prime power p**k <= x."""
    total = []
    for p in primes:
        p = int(p)
        pk = p
        while pk <= x:
            total.append(math.log(p))
            pk *= p
    return math.fsum(total)


def main():
    xmax = int(sys.argv[1]) if len(sys.argv) > 1 else 10**10
    (up_r, up_x), (dn_r, dn_x) = scan(xmax)

    print(f"scanned 1500 <= x <= {xmax:,}")
    print(f"  max (psi(x) - x)/sqrt(x)  = {up_r:.9f}   just after  x = {up_x:,}")
    print(f"  max (x - psi(x))/sqrt(x)  = {dn_r:.9f}   just before x = {dn_x:,}")
    print(f"  largest |psi - x|/sqrt(x) = {max(up_r, dn_r):.9f}")
    print(f"  as a share of 4/5         = {100 * max(up_r, dn_r) / 0.8:.4f}%")

    x = up_x
    primes = primes_upto(x)
    psi = psi_at(x, primes)
    print(f"\nexact check at x = {x:,}")
    print(f"  psi(x)            = {psi:.9f}")
    print(f"  psi(x) - x        = {psi - x:.9f}")
    print(f"  (psi - x)/sqrt(x) = {(psi - x) / math.sqrt(x):.9f}")
    print(f"  (4/5)sqrt(x)      = {0.8 * math.sqrt(x):.6f}, so {100 * (psi - x) / (0.8 * math.sqrt(x)):.4f}% used")
    sch = math.sqrt(x) * math.log(x) ** 2 / (8 * PI)
    print(f"  Schoenfeld bound  = {sch:.2f}, so {100 * (psi - x) / sch:.2f}% used")


if __name__ == "__main__":
    main()


