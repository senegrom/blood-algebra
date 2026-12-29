# How the library is built

## The parts, from below

| Folder | What it has | Rests on |
| --- | --- | --- |
| `number` | `Whole` and `Fraction`, of any size; `Limits` and `GivenUp`, for what would take too long | |
| `poly` | `Poly`, polynomials in several letters with whole coefficients, their greatest common divisors and factors; `Ratio`, their quotients in lowest terms | `number` |
| `digits` | `Real` and `Complex` with as many digits as wanted, and the functions of them | `number` |
| `term` | `Kernel` and `Term`: expressions, reading and writing them, and their order | `number` |
| `eval` | working out an expression: what the arguments go through, patterns, definitions and rules; sums, products and powers | `term`, `digits` |
| further ones | functions such as `Sin`, `Factor`, `D`, `Det`, one folder for each kind | all of these |

`number`, `poly` and `digits` know nothing of expressions and are of use by themselves.

## Expressions

A `Kernel` holds every expression once, and a `Term` is its number there. So a `Term` can be copied and compared like a number, equal parts take no more room than one, and what has been found out about an expression can be noted beside it.
Whatever makes an expression needs the kernel: `k.make(PLUS, [a, b])`, `k.read("a+b")`. Nothing is worked out until `k.evaluate(t)`.

An expression is a name, a number, a text, or a head with arguments, as in Symja and Mathematica: `a+2*b` is `Plus(a, Times(2, b))`. The names that the library knows have fixed numbers, which are written down in `term/names.blood` by
`tools/names.py`. So a function that looks at an expression is a `match k.what(t) { PLUS => .., TIMES => .. }`.

How an expression is typed and written, in which order its parts stand, and what a function makes of it are as in Symja, with round brackets: `Sin(x)`. Where this library differs on purpose, the test says why.

## Rules for the code

- One namespace, `algebra`. A file begins with what it is for. If it is a translation, the next line says of what, by whom and under which licence, and `NOTICE.md` has the rest.
- Exact numbers stay exact. A double is used only where somebody typed a decimal or asked for one, and to find out quickly that something is *not* zero.
- What the caller has to see to is a `requires`. What can be wrong with something from outside is a `fails`. What can take very long takes `Limits` and fails with `GivenUp`; it never just runs on.
- Every way to a result that could be wrong is proven or checked before it is given out: a common divisor by dividing, a factorisation by multiplying.
- Short and plain. No second way to do the same, nothing kept for later.

## Rules for the tests

- Every part is held against programs that have been in use for years: Python, SymPy, mpmath, JAS, Symja. A script in `tools` writes their results into a `reference.txt` beside the tests, from fixed random numbers, so that everybody can write it anew.
- Then the laws that need no other program, on random cases: what is written reads back the same, `a/b*b` is `a`, a common divisor divides both.
- A deliberate fault in the code has to be noticed by a test.

## The order of work

1. `poly`, `digits`, `term`: the foundation.
2. `eval`, with sums, products and powers.
3. Roots, `I`, `Pi` and the elementary functions, exactly and with many digits; the search for a zero by numbers.
4. `Expand`, `Together`, `Factor`, `Simplify`; lists and determinants; derivatives, sums, limits, simple integrals.
5. A matrix of such expressions, solved step by step. That is the first release.
