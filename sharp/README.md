---
title: "How close the primes get to Ramaré's 4/5"
permalink: /sharp/
description: "The verified bound |psi(x) - x| <= (4/5) sqrt(x) is 98.8% attained at x = 110102617, where the constant nearly binds and a loop over integers finds nothing."
---

# How close the primes get to Ramaré's 4/5

Ramaré proved, and the Lean development in `PrimeNumberTheoremAnd` now kernel-checks, that

```
|ψ(x) − x| ≤ (4/5)·√x        1500 ≤ x ≤ 10¹⁰
```

where `ψ(x) = Σ_{p^k ≤ x} log p` counts prime powers with weight `log p`.

A statement like that invites the same question every explicit bound invites: how much room is
left in it? If the true ratio never gets near 4/5, the constant is soft and the bound will be
superseded quietly. If it gets close, the constant is doing real work, and anyone hoping to extend
the range should know where the wall is.

The answer, over the range the theorem covers, is close. The ratio

```
(ψ(x) − x) / √x
```

reaches **0.790592755**, at `x = 110,102,617`. That is **98.82%** of 4/5.

The other side never comes as close. The largest value of `(x − ψ(x))/√x` in the same range is
**0.750902444**, approached at `x = 36,917,099`. So the constant is pinned on the side where ψ
runs ahead of x, and the two sides differ by more than a rounding error: 0.79 against 0.75, with
4/5 above both.

## Why the worst point is not an integer

This is the part that is easy to get wrong, and I got it wrong before writing this page.

ψ is a step function. It jumps by `log p` at each prime power and sits still in between. On a step
`[c, c′)`, ψ is the constant `ψ(c)`, so the ratio is

```
(ψ(c) − x) / √x
```

whose numerator falls as x grows while the denominator grows. The ratio on the step is therefore
**largest immediately after the jump**, as x → c⁺, and smallest at the far end.

So the supremum over a range does not sit at an integer, or at a prime, or at a convenient round
number. It sits at a left limit. 110,102,617 is prime, which is why it is a jump point at all, but
reading the ratio there means reading it *after* the jump, at x slightly greater than the prime.

A version of this page that sampled integers would have reported 0.7102 at x = 24,137 and called it
a day. That is not the maximum of anything.

## What 4/5 is being compared against

| x | ψ(x) − x | (ψ(x) − x)/√x | (4/5)√x |
|---|---|---|---|
| 10⁵ | +51.56 | +0.1631 | 252.98 |
| 10⁶ | −413.40 | −0.4134 | 800.00 |
| 10⁷ | −1460.60 | −0.4619 | 2529.82 |
| 10⁸ | −1757.20 | −0.1757 | 8000.00 |
| 10⁹ | +1595.99 | +0.0505 | 25298.22 |
| 10¹⁰ | +42119.83 | +0.4212 | 80000.00 |

Every one of those rows is far from the bound. The maximum is hiding between them, at
1.1 × 10⁸, not at the end of the range and not at a power of ten. This is the usual situation with
these error terms: the ratio wanders, and the record is found by looking at all of it.

The last row is the one worth a second glance. ψ(10¹⁰) = 10¹⁰ + 42119.83. The
`PrimeNumberTheoremAnd` PR gives the interval [41663.66, 42576.03] for that same quantity, from a
kernel-checked sieve. My figure sits 0.01 from the midpoint of that interval. Two computations,
one of them formal, agreeing on the number.

## What this does not show

Four things, and they matter more than the result does.

**It says nothing about the Riemann Hypothesis.** `|ψ(x) − x| ≤ (4/5)√x` on a finite range is a
theorem of elementary number theory. The Riemann Hypothesis is equivalent to
`|ψ(x) − x| ≤ √x log²x / (8π)` for all `x ≥ 73.2`. Different statements with different shapes, and
the second has a log²x that the first does not.

To see how different, evaluate both at the record point. The Schoenfeld form allows 143,151.74 at
x = 110,102,617. The deviation there is 8,295.67. The Schoenfeld bound is **94.2% unused**, while
4/5 is 1.2% from binding. The elementary constant is the tight one here, and the one that is
supposed to be sharp is nowhere near.

**It does not improve Ramaré.** 4/5 is a theorem for all x in the range. A computation that finds
0.7906 has not tightened 0.8; it has measured how much slack is in it. Proving a better constant
needs different mathematics, not more sieve.

**This is a finite check, and a finite check is not a proof of the bound.** It is a proof about the
numbers below 10¹⁰. That is what the theorem needs — the range is finite, so a complete sieve
settles it — but the sieve has to be correct. The point of publishing the script is that you can
read it and decide.

**I could not find this number published anywhere.** That is not the same as it being new. It is an
obvious thing to compute, the range is fixed, and the answer is one line of code if you already
have a segmented ψ. If it is in the literature, I have not seen it, and I would rather say so than
claim priority on arithmetic anyone could do.

## A remark about ϑ

Same machinery, one substitution. Write `ϑ(x) = Σ_{p ≤ x} log p`. Then ψ − ϑ is the collection of
prime powers with k ≥ 2, the largest term being ϑ(√x).

Over the whole range below 10¹⁰, ϑ(x) < x. Always. The gap is not small either: `(x − ϑ(x))/√x`
reaches 0.2604, at the same prime 110,102,617, where the prime-square term is exactly what is
pushing ψ above x.

Meanwhile ψ(x) first overtakes x at x = 19, where ψ(19) = 19.2657. So the prime powers of order
two and above are what carry ψ across the line, and ϑ has not followed, below 10¹⁰ at least. Both
functions are expected to cross x infinitely often. Nothing here says otherwise. It says the first
ϑ crossing is past 10¹⁰, which is the kind of statement that gets harder to believe the longer you
look at what ψ is doing at 1.1 × 10⁸.

## The tighter constant is a different one

There is a second bound over the same range, and it belongs to Büthe rather than Ramaré. In
`PrimeNumberTheoremAnd` it is `IEANTN/Buthe.lean`, `sieve_bound`, still a `sorry`:

```
−0.8 ≤ (t − ψ(t))/√t ≤ 0.81        100 ≤ t ≤ 5·10¹⁰
```

That is Equation (6.2) of Büthe's paper, from an Eratosthenes sieve. The two constants look like a
single interval, but they are governed by opposite tails of `(t − ψ(t))/√t`, and the tighter one is
not the one I expected. Over the full interval the statement covers, `[100, 5·10¹⁰]`, the sieve gives

```
max (ψ(t)−t)/√t  = 0.790592754   just after  t = 110,102,617   → 98.82% of 0.80
max (t−ψ(t))/√t  = 0.803234866   just before t = 1,423         → 99.16% of 0.81
```

The `0.81` side binds at `t = 1423`, a small number, not out near `5·10¹⁰`, and it leaves **0.0068**.
The `0.8` side, the Ramaré record, leaves 0.0094. So over the range where both apply, the binding
constant is Büthe's upper end, not Ramaré's.

Both records are below `10¹⁰`, and running the remaining factor of five to `5·10¹⁰` does not move
either one. That is worth stating precisely because it is the boring outcome: the binding points sit
so far below the top of the range that there is nothing for the top of the range to do. The ratio at
`t = 5·10¹⁰` is `0.197`, a quarter of the record.

### The trap in that number

At `t = 1423` the ratio is `0.6108`. It is smaller there because 1423 is prime, so ψ jumps and the
ratio falls. The supremum `0.803235` is not at any integer: it is at `t → 1423⁻`, where ψ still holds
its old value `ψ(1409) = 1392.6998`.

Sampled at integers, the largest value below 1423 is at `t = 1422`, giving `0.776999`. The true
supremum is `0.803235`. The difference is `0.0262`, which is **3.9×** the margin that actually exists
under `0.81`. A sweep that only reports integers will conclude the constant is comfortable when it is
99.16% consumed.

That is a specific hazard for the Lean campaign, and it is the same one as above in a sharper form.
If a checker establishes the bound at integer `t` and closes the gap by monotonicity, it has to close
it from the correct side: on `[c, c′)` the supremum of `(t − ψ(t))/√t` is at `c⁻`, so the endpoint
that matters is the left one, and monotonicity on the step does not reach it from an interior or
right-hand sample.

## Table 1, row by row

Büthe's Table 1 is the dyadic companion to (6.2): for each listed `x` it claims

```
M⁻ ≤ (t − ψ(t))/√t ≤ M⁺        on  [x, 2x]
```

and those rows are what `Buthe.eq_6_2` consumes. Rows disagree with (6.2) in one direction each, so
they are not redundant with it — for `x = 10¹⁰` the table's `M⁻ = −0.77` is *tighter* than the `−0.8`
that (6.2) supplies, and its `M⁺ = 0.85` is *looser* than `0.81`. For `x = 2·10¹⁰` both sides are
tighter.

Three rows measured, at the exact one-sided limits:

```
x = 10^10     [10^10, 2·10^10]   max f = +0.724820   at t → 11,467,849,447⁻     85.27% of M⁺
                                 min f = −0.638829   at t → 10,016,844,407⁺     82.96% of M⁻
x = 2·10^10   [2·10^10, 4·10^10] max f = +0.514716   at t → 25,752,741,457⁻     80.42% of M⁺
                                 min f = −0.622208   at t → 21,728,785,387⁺     82.96% of M⁻
x = 4·10^10   [4·10^10, 8·10^10] max f = +0.670806   at t → 50,229,461,677⁻     83.85% of M⁺
                                 min f = −0.557983   at t → 55,036,621,907⁺     76.44% of M⁻
```

All three hold, none closely. The `82.96%` on the first two rows is a coincidence, not a copy —
the two ratios differ by 0.004 percentage points and nothing in the arithmetic relates them.

The shape is worth stating because it is easy to get backwards, and I did. `f(t) = (t − ψ(t))/√t`
rises across each step, since `f′ = (t + ψ(t))/(2t^{3/2}) > 0`, and drops by about `log p/√t` at each
prime power. So the maximum is at `c⁻`, just *before* a jump, and the minimum at `c⁺`, just *after*
one. The third row shows why this matters beyond bookkeeping: its maximum sits at `t = 50,229,461,677`,
which is past `5·10¹⁰`, the top of the range (6.2) covers. Row 3 is not implied by (6.2) even in part.

Rows above `x = 2·10¹⁰` all extend past `5·10¹⁰` — row 3's interval alone reaches `8·10¹⁰` — so every
one of them needs its own sweep. `check_table1.py` runs one row at a time and prints the percentage
of each constant used.

## Checking it

One file, standard library only.

```
python3 check_sharp.py 1000000000     # to 10^9, about 25 seconds
python3 check_sharp.py                # to 10^10, about 4 minutes
python3 check_buthe.py 10000000000    # Büthe's two constants, about 4 minutes
python3 check_buthe.py                # both to 5*10^10, about 20 minutes
python3 check_table1.py --row 1       # table rows: 6, 12, 25 min on one core
python3 check_table1.py --row 2
python3 check_table1.py --row 3
```

It sieves in segments, so it uses memory proportional to √x rather than x, and it tracks the
one-sided limits properly. The last of those is the only subtle part: on each step it evaluates the
ratio at both ends, because the maximum is at the left end and the minimum at the right, and a loop
over integers finds neither.

The output ends with an independent recomputation of ψ at the record point by direct summation,
`fsum` over every prime power up to 110,102,617. That reloads a fresh sieve to 1.1 × 10⁸ and adds
about seven seconds. It agrees with the segmented pass to ten digits:

```
psi(110102617)  = 110110912.6735041
psi - x         = 8295.6735041
(psi - x)/sqrt  = 0.7905927550
share of 4/5    = 98.8240944%
```

---

*If you want the argument that produced these numbers scrutinised, the whole thing is in
[`check_sharp.py`](check_sharp.py) — 130-odd lines of arithmetic and a segmented sieve. If you find
an error, it will be a specific one and I would like to hear it.*
