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

## Numbers with many digits

Every operation of a `Real` or a `Complex` is told how many binary digits its result is to have, and gives them all, but for one unit in the last: `x.sin_cos(170)`, `z.gamma(170)`. In a `Complex` that holds for each of the two parts, however
much smaller one is. It holds for one operation, not for many in a row: where a sum nearly cancels, the digits that its parts had wrong come to the front. So whoever works out an expression looks at the sizes of the parts and of the sum, and
does it again with more digits if too few are left. Something that gets smaller as often as that is done is a candidate for zero.

A function that has no value there, such as the logarithm of 0, gives nothing, and so does one whose value has more than 2^40 digits before or behind the point.

## Polynomials

A `Poly` has its terms in lexicographic order, in two rows of words. In the first the powers stand, four letters in a word, so that terms compare, multiply and divide like numbers, also with thirty letters. In the second the coefficients stand,
each in as many words as the largest one needs, mostly one. So a polynomial takes two pieces of memory, however many terms it has.

Whatever divides several polynomials is first looked for modulo a prime of 62 binary digits, with numbers in the place of the letters. That says how high the powers of a common divisor can be at most. Mostly that is 0, which is a proof that there is none.
Otherwise it is put together from its values, one letter after the other, as Richard Zippel proposed, and then divided into both. If that goes without a rest and its powers are as high as they can be, it is the greatest one, whatever the prime and the numbers were.

Irreducible factors are found in the same way from those of a polynomial in one letter. That one is split modulo a prime (Cantor and Zassenhaus), lifted to a power of it (Hensel), and its parts are combined.
A factor in several letters is irreducible because the one in one letter is. Combining can take very long for a few polynomials, and then `Limits` ends it. The usual ones of that kind, such as `x^360-12` and `x^720-1`,
never come to that: they go from x to x^2, from there to x^4 and so on, and each time the numbers at both ends or the factors so far say at once what happens.

A `Ratio` is a quotient of two that have nothing in common, not even a number. It cancels as `Fraction` does: only what can have something in common is looked at.

## Expressions

A `Kernel` holds every expression once, and a `Term` is its number there. So a `Term` can be copied and compared like a number, equal parts take no more room than one, and what has been found out about an expression can be noted beside it.
Whatever makes an expression needs the kernel: `k.make(PLUS, [a, b])`, `k.read("a+b")`. Nothing is worked out until `k.evaluate(t)`.

An expression is a name, a number, a text, or a head with arguments, as in Symja and Mathematica: `a+2*b` is `Plus(a, Times(2, b))`. The names that the library knows have fixed numbers, which are written down in `term/names.blood` by
`tools/names.py`. So a function that looks at an expression is a `match k.what(t) { PLUS => .., TIMES => .. }`.

How an expression is typed and written, in which order its parts stand, and what a function makes of it are as in Symja, with round brackets: `Sin(x)`. Where this library differs on purpose, the test says why.

`k.read(text)` and `k.write(t)` share one table of operators, `term/operators.blood`, so a new one is a line there. What is written means the same when it is read again, but a decimal has no more than six digits then, `HoldForm` is not
shown, and a name that a program has made with capitals, such as `Foo`, is read as `foo`. `k.write_full(t)` shows the whole structure. `k.compare(a, b)` is the order in which the parts of a sum and a product stand: `x`, `2*x` and `x^2` are
neighbours, and it never goes round in a circle, which cannot be said of every order of this kind.

## Working out

`k.evaluate(t)` works out the head, then the arguments, as far as the marks of the head allow (`IS_HOLD_FIRST` and its relatives), spreads what is flat, puts in order what has no order, looks for a definition, then for what is built in, and does
all that again until nothing changes. What has been seen to be its own value is noted as such and costs nothing the next time, until a name in it gets another meaning. A condition, as in `f(x_) := x /; ready`, can look at names that are not in the
expression. What depends on such a one is looked at again after every definition.

A function is built in by one line in `eval/built_in.blood`: the first part is for those whose arguments are worked out, the second one for the few that hold them, such as `If`. The line says for how many arguments it is there and calls a method
that gives the new expression, or nothing if the call stays as it is. The new expression is worked out again, so `Sqrt(x)` only has to say `Power(x, 1/2)`.

Numbers of all kinds are put together by `Number.add` and its relatives. Whatever is a number but does not look like one, as `Sqrt(2)-1`, can be asked for its sign: `k.sign(t)` works with doubles and an estimate of their error, and says
nothing where that is not enough. A function with the mark `NumericFunction` takes part in that as soon as it gives a double for a double: how far it can be off is found by asking it for the values around its argument. All roots of numbers
and constants in a product are brought into one form (`eval/roots.blood`), in whatever order and in whatever powers of the same primes and constants they were typed; Symja has several forms there. Where the minus stands in a product with a
sum, as in `-(a+b)*x` and `(-a-b)*x`, is left as it was typed, as in Symja, but a sum sees that the two are the same.

What goes wrong is said by `k.say(..)` and fetched by the caller with `k.take_messages()`. Nothing is printed. `Limits` say how long, how far and how deep to work: beyond them `evaluate` fails with `GivenUp`, and the kernel can go on with
something else. An expression with more parts than there may be steps is given up as well, where each part counts as often as it occurs. So whoever goes through a value, to write it for example, comes to an end.

## Rules for the code

- One namespace, `algebra`. A file begins with what it is for. If it is a translation, the next line says of what, by whom and under which licence, and `NOTICE.md` has the rest.
- Exact numbers stay exact. A double is used only where somebody typed a decimal or asked for one, as a first guess that is then worked out further, and to find out quickly that something is *not* zero.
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
