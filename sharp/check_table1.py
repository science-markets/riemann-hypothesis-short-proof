#!/usr/bin/env python3
"""Check rows of Buthe's Table 1 against the truth.

Table 1 (arXiv:1511.02032v2, Section 6; transcribed as `table_1` in
PrimeNumberTheoremAnd/IEANTN/Buthe.lean) asserts, for each listed x,

    M- <= (t - psi(t))/sqrt(t) <= M+        for all t in [x, 2x]

Both constants are one-sided limits, and they are governed by opposite sides
of a jump. On a step [c, c'), psi is constant, so with f(t) = (t-psi(t))/sqrt t,

    f'(t) = (t + psi(t)) / (2 t^{3/2}) > 0

f rises across every step and drops by about log(p)/sqrt(t) at each prime
power. So:

    max f  is at a right limit  t -> c'-   (just before a jump)
    min f  is at a left  limit  t -> c'+   (just after a jump)

Neither is at an integer, and the very first step in the range has to be
handled explicitly: its right limit is at the first prime power >= x, and a
loop that skips that one reports the maximum of nothing.

Getting the endpoints wrong is cheap and fails quietly. A hand calculation that
took psi(1627+) before the jump gave f = -0.3665 there; the truth is -0.5498.
That is not a rounding difference, it is the jump itself.

    scan(1000, 2000)  ->  0.8032348661 at 1423-,  -0.5498046153 at 1627
    brute force       ->  the same, to 1e-13

Usage:
    python3 check_table1.py 10000000000 20000000000     # one range
    python3 check_table1.py --row 2                     # row 2 of the table
"""

import math
import sys

from check_sharp import walk

# (x, M-, M+) as transcribed in Buthe.lean
TABLE = [
    (10**10, -0.77, 0.85),
    (2 * 10**10, -0.75, 0.64),
    (4 * 10**10, -0.73, 0.80),
    (8 * 10**10, -0.80, 0.86),
    (16 * 10**10, -0.88, 0.68),
    (32 * 10**10, -0.88, 0.78),
    (64 * 10**10, -0.66, 0.74),
    (10**12, -0.80, 0.81),
    (2 * 10**12, -0.79, 0.76),
    (4 * 10**12, -0.73, 0.73),
    (8 * 10**12, -0.80, 0.76),
    (16 * 10**12, -0.80, 0.68),
    (32 * 10**12, -0.67, 0.93),
    (64 * 10**12, -0.78, 0.77),
    (10**14, -0.79, 0.72),
    (2 * 10**14, -0.60, 0.76),
    (4 * 10**14, -0.65, 0.73),
    (8 * 10**14, -0.81, 0.88),
    (16 * 10**14, -0.66, 0.86),
    (32 * 10**14, -0.74, 0.86),
    (64 * 10**14, -0.73, 0.66),
    (10**16, -0.88, 0.74),
    (2 * 10**16, -0.87, 0.70),
    (4 * 10**16, -0.65, 0.73),
    (8 * 10**16, -0.82, 0.77),
    (16 * 10**16, -0.71, 0.92),
    (32 * 10**16, -0.78, 0.71),
    (64 * 10**16, -0.94, 0.82),
    (128 * 10**16, -0.94, 0.75),
    (256 * 10**16, -0.82, 0.86),
    (512 * 10**16, -0.83, 0.94),
]


def scan(lo, hi):
    """Exact extrema of f(t) = (t - psi(t))/sqrt(t) on [lo, hi].

    Returns (fmax, t_at_fmax, fmin, t_at_fmin, psi_below_lo).
    """
    psi = 0.0
    fmax, tmax = -9e18, None
    fmin, tmin = 9e18, None
    started = False
    prev = 2

    for t, inc in walk(hi):
        if t == prev:
            psi += inc
            continue

        if t > lo:
            # right limit at t: f just before the jump at t
            f = (t - psi) / math.sqrt(t)
            if f > fmax:
                fmax, tmax = f, t
            # left limit at t: f just after the jump at t
            g = (t - (psi + inc)) / math.sqrt(t)
            if g < fmin:
                fmin, tmin = g, t
        else:
            # still below lo; the step containing lo starts its range here
            started = True

        if not started and t >= lo:
            # lo lies in the step that ended just before t: f at lo+ is
            # f at t-, unchanged, but evaluated at lo
            f = (lo - psi) / math.sqrt(lo)
            if f > fmax:
                fmax, tmax = f, lo
            if f < fmin:
                fmin, tmin = f, lo
            started = True

        psi += inc
        prev = t
    return fmax, tmax, fmin, tmin, psi


def report(lo, hi, mmin, mplus):
    fmax, tmax, fmin, tmin, _ = scan(lo, hi)
    print(f"range [{lo:,}, {hi:,}]   table row says (M-, M+) = ({mmin:+.2f}, {mplus:+.2f})")
    print(f"  max f = {fmax:+.6f}   at t -> {tmax:,}-"
          f"     {100 * fmax / mplus:5.2f}% of M+"
          f"   {'OK' if fmax <= mplus else 'VIOLATED'}")
    print(f"  min f = {fmin:+.6f}   at t -> {tmin:,}+"
          f"     {100 * fmin / mmin:5.2f}% of M-"
          f"   {'OK' if fmin >= mmin else 'VIOLATED'}")
    print(flush=True)


def main():
    a = sys.argv[1:]
    if a and a[0] == "--row":
        x, m, p = TABLE[int(a[1]) - 1]
        report(x, 2 * x, m, p)
    else:
        lo = int(a[0]) if a else 10**10
        hi = int(a[1]) if len(a) > 1 else 2 * lo
        row = next((r for r in TABLE if r[0] == lo), None)
        report(lo, hi, *(row[1:] if row else (-9, 9)))


if __name__ == "__main__":
    main()
