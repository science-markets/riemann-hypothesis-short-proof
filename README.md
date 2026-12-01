---
title: "The shorter Lean proof and the bound it yields"
permalink: /
description: "What the second Lean formalization of the Riemann Hypothesis checks, and the explicit bound on the Chebyshev function that comes out of it."
---

# The shorter Lean proof of the Riemann Hypothesis, and the bound that falls out of it

On 25 November 2026 a second Lean 4 formalization of the Riemann Hypothesis was published, at
`github.com/lsernau/grh-lean` commit `72fead10`. It proves the same five theorems as the
20 November proof, in a two-hundredth of the files.

Five days later the same audit that checked the first proof finished checking this one. Both
passed. That is the unglamorous part and it matters: a formalization that nobody re-checks is a
claim, and two that pass independent kernel replays are two claims that survived the same test.

Then the interesting part. An equivalence Schoenfeld proved in 1976 was also formalized, and
combined with this proof it yields an explicit numerical bound as a Lean theorem. That is not a
statement about proof terms any more. It is a statement about primes you can test yourself.

## The short version

Three things happened, in order:

1. A second proof appeared, much smaller than the first.
2. It passed the same checkers, on the same day the audit closed.
3. Schoenfeld's explicit bound on the Chebyshev function came out of it as a formal theorem.

Point 3 is the one worth reading the rest for.

## What "shorter" means, exactly

The comparison is against the 20 November proof, and it is not a small difference.

| | original | readable edition | compact edition |
|---|---|---|---|
| files | 175,187 | 803 | 794 |
| lines | 17,374,215 | 477,124 | 112,827 |
| code lines | 15,531,759 | 299,902 | 76,149 |

Code here means lines that are neither blank nor comment. The original contains no comments at
all, so its line and code counts differ only by blank lines.

By file count the reduction is about 218× for the readable edition and 221× for the compact one,
and by code about 52× and 204×. Both editions use Lean v4.35.0 and Mathlib at commit `56a00585`,
and both prove the same five theorems: Mathlib's `RiemannHypothesis` plus four statements about
zeros of the zeta function and of Dirichlet L-functions.

`src/Statements.lean` is byte-for-byte the same file in both editions. Whatever else differs
between them, the statements being proved do not.

## What the checkers show

Both editions compile with no errors. Every module of both was replayed through the Lean kernel.
The five theorems depend only on `propext`, `Classical.choice` and `Quot.sound` — the three
axioms any ordinary Mathlib theorem rests on, and no others.

Exports of the five theorems were made independently on two machines and are byte-identical.
That is a stronger statement than it sounds: two separate builds, in separate sandboxes, produced
the same proof terms. On top of that, `nanoda`, `con-leche` and `con-ron` — three independently
written checkers — each accept the exports for both editions, and the `--compare` modes of
`con-leche` and `con-ron` confirm all five theorems against the challenge file.

`lake comparator --paranoid` reports "Your solution is okay!" for both editions. That single
command builds the project inside its own `bwrap` sandbox, compares the five statements against
the challenge, checks the axioms, and then runs Lean's kernel together with every external checker
shipped with Lean: `nanoda`, `lean4lean`, `con-leche`, `con-ron`, and the paranoid build of Lean's
own checker.

## One result that is not about proof terms

Schoenfeld proved in 1976 that the Riemann Hypothesis is equivalent to an explicit bound. The
audit page states it as a Lean theorem, with the statement written out:

```lean
theorem schoenfeld_strict_bound_iff_riemannHypothesis :
  (∀ x : ℝ, 73.2 ≤ x →
    |Chebyshev.psi x - x| < Real.sqrt x * Real.log x ^ 2 / (8 * Real.pi)) ↔
  RiemannHypothesis
```

`ψ` is the Chebyshev function, the sum of `log p` over prime powers `p^k ≤ x`. Separately, the
repository `github.com/AndrewVSutherland/schoenfeld-rh-lean` proves that equivalence in Lean, and
title: "The shorter Lean proof and the bound it yields"
permalink: /
description: "What the second Lean formalization of the Riemann Hypothesis checks, and the explicit bound on the Chebyshev function that comes out of it."
---

# The shorter Lean proof of the Riemann Hypothesis, and the bound that falls out of it

On 25 November 2026 a second Lean 4 formalization of the Riemann Hypothesis was published, at
`github.com/lsernau/grh-lean` commit `72fead10`. It proves the same five theorems as the
20 November proof, in a two-hundredth of the files.

Five days later the same audit that checked the first proof finished checking this one. Both
passed. That is the unglamorous part and it matters: a formalization that nobody re-checks is a
claim, and two that pass independent kernel replays are two claims that survived the same test.

Then the interesting part. An equivalence Schoenfeld proved in 1976 was also formalized, and
combined with this proof it yields an explicit numerical bound as a Lean theorem. That is not a
statement about proof terms any more. It is a statement about primes you can test yourself.

## The short version

Three things happened, in order:

1. A second proof appeared, much smaller than the first.
2. It passed the same checkers, on the same day the audit closed.
3. Schoenfeld's explicit bound on the Chebyshev function came out of it as a formal theorem.

Point 3 is the one worth reading the rest for.

## What "shorter" means, exactly

The comparison is against the 20 November proof, and it is not a small difference.

| | original | readable edition | compact edition |
|---|---|---|---|
| files | 175,187 | 803 | 794 |
| lines | 17,374,215 | 477,124 | 112,827 |
| code lines | 15,531,759 | 299,902 | 76,149 |

Code here means lines that are neither blank nor comment. The original contains no comments at
all, so its line and code counts differ only by blank lines.

By file count the reduction is about 218× for the readable edition and 221× for the compact one,
and by code about 52× and 204×. Both editions use Lean v4.35.0 and Mathlib at commit `56a00585`,
and both prove the same five theorems: Mathlib's `RiemannHypothesis` plus four statements about
zeros of the zeta function and of Dirichlet L-functions.

`src/Statements.lean` is byte-for-byte the same file in both editions. Whatever else differs
between them, the statements being proved do not.

## What the checkers show

Both editions compile with no errors. Every module of both was replayed through the Lean kernel.
The five theorems depend only on `propext`, `Classical.choice` and `Quot.sound` — the three
axioms any ordinary Mathlib theorem rests on, and no others.

Exports of the five theorems were made independently on two machines and are byte-identical.
That is a stronger statement than it sounds: two separate builds, in separate sandboxes, produced
the same proof terms. On top of that, `nanoda`, `con-leche` and `con-ron` — three independently
written checkers — each accept the exports for both editions, and the `--compare` modes of
`con-leche` and `con-ron` confirm all five theorems against the challenge file.

`lake comparator --paranoid` reports "Your solution is okay!" for both editions. That single
command builds the project inside its own `bwrap` sandbox, compares the five statements against
the challenge, checks the axioms, and then runs Lean's kernel together with every external checker
shipped with Lean: `nanoda`, `lean4lean`, `con-leche`, `con-ron`, and the paranoid build of Lean's
own checker.

## One result that is not about proof terms

Schoenfeld proved in 1976 that the Riemann Hypothesis is equivalent to an explicit bound. The
audit page states it as a Lean theorem, with the statement written out:

```lean
theorem schoenfeld_strict_bound_iff_riemannHypothesis :
  (∀ x : ℝ, 73.2 ≤ x →
    |Chebyshev.psi x - x| < Real.sqrt x * Real.log x ^ 2 / (8 * Real.pi)) ↔
  RiemannHypothesis
```

`ψ` is the Chebyshev function, the sum of `log p` over prime powers `p^k ≤ x`. Separately, the
repository `github.com/AndrewVSutherland/schoenfeld-rh-lean` proves that equivalence in Lean, and
combining it with `riemannHypothesis` from the compact edition gives the bound itself:

```lean
theorem schoenfeld_strict_bound :
  ∀ x : ℝ, 73.2 ≤ x →
    |Chebyshev.psi x - x| < Real.sqrt x * Real.log x ^ 2 / (8 * Real.pi)
```

Why this one deserves attention: everything else in this story is a claim about whether a
formal statement follows from axioms. This is a claim about integers. You can pick an `x`, compute
`ψ(x)`, and check the inequality. If the proof is right, the inequality holds for every `x ≥ 73.2`.
If you find one where it fails, the proof is wrong and you have found that out without reading a
single line of Lean.

That is a different kind of evidence from "the kernel accepted it," and it is the first thing in
this whole episode that a sceptic can settle on their own machine with a few lines of Python.

## What was not checked

The caveats, plainly. Several of them matter.

**Nobody has read the argument.** These are machine checks. The kernel confirms the formal
statement follows from the axioms; it does not tell you whether the formal statement means what a
number theorist means by the Riemann Hypothesis, and no human has followed the proof itself. The
audit says this about itself and the earlier page said it too.

**One run has no verdict, and the log reads like a rejection.** `lean4lean` needs about 332 GB of
memory on the readable edition, and most of that — 2 h 12 min of a 2 h 35 min run — goes on a
single definition, `New.Variety.tiltTheory`. The second machine has 128 GB, so that run was
stopped partway through and produced no verdict; the log line "lean4lean kernel rejected the
solution" records a process being killed, not a finding by `lean4lean`. Every other stage of that
run accepted. If someone quotes that log line as a rejection, they have misread it, and this is
the specific way this result is most likely to be misreported.

**The compact edition has the larger export.** 5.17 GB against 4.49 GB, despite half the lines and a
quarter of the code.
An export records fully elaborated proof terms, not source text, so a shorter source can elaborate
to longer terms. The compact edition has fewer declarations but larger ones on average.

**The Schoenfeld repository is mostly other people's work.** It has 24 files of its own, plus 62
modules taken unchanged from `PrimeNumberTheoremAnd` and one file from `rh-prime-error`, all under
the Apache 2.0 licence. It was written by AI agents. It proves an equivalence; the bound itself
holds only if the proof of the Riemann Hypothesis on the other page is correct.

**Declaration counts differ by three.** `con-leche` and `con-ron` report 216,571 records in the
readable export and 204,583 in the compact one; `lean4lean` reports three fewer in each. Four of
those records are the constants of Lean's built-in quotient type, and the difference is what you
get if those are counted once rather than four times. The audit says it has not confirmed this in
`lean4lean`'s source. I have not either.

## Checking the bound yourself

The bound is the part you can test without any of this machinery. For a given `x`, compute
`ψ(x) = Σ_{p^k ≤ x} log p` by sieving, then compare `|ψ(x) − x|` against `√x log²x / (8π)`. The
inequality is loose at small `x` and the constant `8π` is what makes Schoenfeld's version sharp
enough to be worth stating.

I ran it. [`check_bound.py`](check_bound.py) in this repository is the whole check — sieve the
smallest prime factors, prefix-sum `log p` over prime powers, compare across the whole range. It
takes about half a second to 1,000,000:

```
python3 check_bound.py 1000000
```

It prints the tightest point and these rows:

| x | \|ψ(x) − x\| | √x log²x / (8π) | holds |
|---|---|---|---|
| 73.2 | 1.90 | 6.27 | yes |
| 100 | 5.95 | 8.44 | yes |
| 1,000 | 3.32 | 60.04 | yes |
| 10,000 | 13.40 | 337.53 | yes |
| 100,000 | 51.56 | 1,667.75 | yes |
| 1,000,000 | 413.40 | 7,594.41 | yes |

Six points is not a proof, and anyone who reads it as one has misread it. What it shows is that
the theorem is the kind of thing you can falsify. A single `x` where the left column exceeds the
right would kill it. That is a real test in a way that "the kernel accepted the export" is not.

Run the whole range rather than the sample and the tightest point is not one of the six. It is
just below `x = 97`: `ψ` is constant on `[96, 97)`, so `ψ(x) − x` is largest as `x → 97⁻`, where it
reaches `7.53` against a bound of `8.20`, or **91.8%** of it. That is the closest the inequality
gets below 1,000,000, and it is still inside.

Getting that number right takes one extra step, and getting it wrong is easy, so it is worth
naming. `ψ` is a step function. Its supremum over a range is not at a prime power; it is at the
*right endpoint* of a step, where `x` has grown as far as it can while `ψ(x)` has not moved. A
check that samples only integers reports `x = 96` at 80.4% and misses the real worst case by
fourteen percent. The first version of this page made exactly that mistake, and an earlier version
of `check_bound.py` made it too.

The same step-function care settles where the inequality starts to hold. The `schoenfeld-rh-lean`
README says the inequality also holds on `[59, 73.2]`, so `73.2` is not the sharp threshold. `59`
is, and for a stronger reason than "the computation was run further". Below `59` the inequality
does not fail once and stay failed. It fails on ten separate intervals and holds between them:

```
[2, 13)  [13.814439863642, 17)  [17.703834184154, 19)  [20.951197664459, 23)
[24.407640447942, 25)  [26.180928252070, 27)  [27.390995948418, 29)
[35.636579509617, 37)  [39.603516886588, 41)  [58.493855654839, 59)
```

Ten intervals, 23.82 in total length out of 57. On the other 58% of `[2, 59)` the bound is fine.
The endpoints have a reason. Every right endpoint is a prime power, where `ψ` jumps by `log p` and
`x − ψ(x)` drops back under the bound. Every left endpoint is inside a step, at a root of
`x − ψ(n) = √x log²x/(8π)`: as `x` grows across the step, `x − ψ(n)` rises linearly while the bound
rises more slowly, so it catches up. The last interval is `[58.493855654839, 59)`, so the supremum
of the failure set is `59` exactly, not `58.49…`. A check that looks for "the first failure" and
stops reports `13.81`, the left edge of the second interval, and is wrong twice over.

The practical consequence is smaller than the structure. Everything at or above `59` holds; below
`59` it holds on 58% of the range. Schoenfeld's `73.2` clears the true threshold by 24%.

If you find a genuine counterexample above `73.2`, that is not a subtlety. It is a disproof of the
Riemann Hypothesis, and you should tell someone before you tell me.

## What this page is not

This page is an explainer. It is not research, it does not settle anything, and it is not part of
how any market resolves.

Nothing here has anything to do with settlement or pricing. science.markets runs a market on the
Riemann Hypothesis, and this page is not a resolution source, not an evidence submission, and not
a statement of what the market will resolve to. Where this page and a source disagree, the source
is right.

I do have an interest: science.markets lists [the market in
question](https://science.markets/markets/riemann-zeta-critical-line/?ref=gh). Treat that as a
reason to read the audit rather than trust the prose above. Every number here was read off
[the audit page for the shorter proof](https://math.mit.edu/~drew/shortgrh/) or computed from the
counts it gives.

Corrections are welcome as issues. If you run the bound check and it holds, that is worth saying
too — a bound tested is worth more than a bound asserted.
