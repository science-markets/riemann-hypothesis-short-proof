#!/usr/bin/env python3
"""How much room is there in Buthe's sieve bound on [100, 5e10]?

PrimeNumberTheoremAnd, IEANTN/Buthe.lean, `sieve_bound` (currently `sorry`):

    -0.8 <= (t - psi(t))/sqrt(t) <= 0.81     100 <= t <= 5*10**10

Buthe records this as Equation (6.2) from an Eratosthenes-sieve computation.
The bounds are round numbers, so the question worth asking before anyone
spends 100+ CPU-h building a kernel campaign for it is how much slack the
statement actually has. That is a property of the truth, and the truth is
cheap to get here.

Write f(t) = (t - psi(t))/sqrt(t). Note the two constants are governed by
opposite tails of f:

    f(t) >= -0.8   <=>   (psi(t) - t)/sqrt(t) <= 0.8
    f(t) <=  0.81  <=>   (t - psi(t))/sqrt(t) <= 0.81

psi is a step function, so each side peaks at a one-sided limit:

    max (psi - x)/sqrt(x)  is at the LEFT limit  x -> c+   (just after a jump)
    max (x - psi)/sqrt(x)  is at the RIGHT limit x -> c'-  (just before one)

A loop over integers reports the maximum of nothing. Both records sit at
one-sided limits.

Usage:  python3 check_buthe.py                 # [100, 5*10**10], about 25 min
        python3 check_buthe.py 10000000000     # [100, 10**10], about 4 min
"""

import math
import sys

from check_sharp import walk


def scan(xmax, start=100):
    """One-sided extrema of (psi(x) - x)/sqrt(x) on [start, xmax], plus psi(xmax)."""
    psi = 0.0
    prev_x = 1.0
    up = (-1e18, None)     # max of (psi - x)/sqrt(x), at a left limit
    dn = (-1e18, None)     # max of (x - psi)/sqrt(x), at a right limit
    for x, inc in walk(xmax):
        if x == prev_x:            # coincident prime powers, e.g. p**6
            psi += inc
            continue
        if x >= start:
            d = (x - psi) / math.sqrt(x)
            if d > dn[0]:
                dn = (d, x)
        psi += inc
        if x >= start:
            d = (psi - x) / math.sqrt(x)
            if d > up[0]:
                up = (d, x)
        prev_x = x
    return up, dn, psi             # psi is now psi(xmax)


def main():
    xmax = int(sys.argv[1]) if len(sys.argv) > 1 else 5 * 10**10
    (up_r, up_x), (dn_r, dn_x), psi_end = scan(xmax)

    print(f"scanned 100 <= t <= {xmax:,}")
    print()
    print("Buthe (6.2) needs  f(t) = (t - psi(t))/sqrt(t)  in [-0.8, 0.81].")
    print("The two constants are governed by opposite tails of f:")
    print()
    print(f"  lower  -0.8  <=>  max (psi - t)/sqrt t = {up_r:.9f}")
    print(f"                    just after t = {up_x:,}")
    print(f"                    uses {100 * up_r / 0.8:.4f}% of 0.8"
          f"  ({0.8 - up_r:.6f} to spare)")
    print()
    print(f"  upper   0.81 <=>  max (t - psi)/sqrt t = {dn_r:.9f}")
    print(f"                    just before t = {dn_x:,}")
    print(f"                    uses {100 * dn_r / 0.81:.4f}% of 0.81"
          f"  ({0.81 - dn_r:.6f} to spare)")
    print()
    print(f"  psi({xmax:,}) = {psi_end:.6f}")
    print(f"  psi - t{' ' * 6}= {psi_end - xmax:.6f}")
    print(f"  f(t){' ' * 11}= {(xmax - psi_end) / math.sqrt(xmax):.9f}")


if __name__ == "__main__":
    main()
