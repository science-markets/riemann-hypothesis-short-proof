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

## Checking it

One file, standard library only.

```
python3 check_sharp.py 1000000000     # to 10^9, about 25 seconds
python3 check_sharp.py                # to 10^10, about 4 minutes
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


