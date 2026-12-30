# blood-algebra

Exact algebra for the language [Blood](https://blood-lang.org), in the manner of [Symja](https://github.com/axkr/symja_android_library): with fractions, letters, roots and functions, and without rounding. `1/3+1/6` is
`1/2`, `(a^2-b^2)/(a-b)` is `a+b`, `Sqrt(8)` is `2*Sqrt(2)`, and `Sin(Pi/6)` is `1/2`.

**That is the goal, and this is the beginning.** What is there already, and what comes:

| Part | State |
| --- | --- |
| Whole numbers of any size, and fractions | works |
| Polynomials with several letters, their common divisors, their irreducible factors and their quotients | works |
| Numbers with many digits, also complex ones, and their functions | next |
| Expressions: keeping them | works |
| Expressions: reading, writing and evaluating them, by rules | next |
| Roots, `I` and `Pi`, and the search for a zero that does not look like one | after that |
| Sines, exponentials, logarithms and their relatives | after that |
| Derivatives, simple integrals, limits, sums, determinants | after that |

The first aim is a matrix whose entries are such expressions, solved step by step without missing a hidden zero. How far it goes from there is open. There is no release yet, and names can still change.

## Use

    let x = algebra.Fraction.parse("1/3")?
    let y = x.add(algebra.Fraction.small(1, 6))
    std.sys.Stdio.write_out("$y\n")?    // 1/2

    let (a, b) = (algebra.Poly.letter(0, 2), algebra.Poly.letter(1, 2))
    let q = algebra.Ratio.of(a.mul(a)?.sub(b.mul(b)?), a.sub(b))?
    std.sys.Stdio.write_out("${q.numerator().to_str(["a", "b"])}\n")?    // a+b

It needs Blood 0.0.25 and nothing else, neither files nor the network. `blood check` and `blood test` work in the top folder.

## How it is proven

Every part is held against other programs that have been in use for years, on numbers and expressions of all kinds, and against laws that need no other program: a common divisor divides both, a fraction times its inverse is 1.
For whole numbers and fractions that is Python: `tools/number_table.py` writes 1,579 lines of results, and the tests compare. For polynomials it is SymPy, with 1,475 lines from `tools/poly_table.py`.

[DESIGN.md](DESIGN.md) says how the library is built, and in which order.

It is written by Claude, an AI. That is one more reason to check everything against something else.

## Where it comes from

Parts are going to be translated from Symja, by Axel Kramer and others, and from [JAS](https://github.com/kredel/java-algebra-system), by Heinz Kredel, which their licences allow under the GPL, and some from
[SymPy](https://www.sympy.org) and [mpmath](https://mpmath.org). Every file of that kind says so at its top, and [NOTICE.md](NOTICE.md) names the authors. So far these are the names of the functions, and one step in splitting polynomials.

This is a work of its own. It is not Symja, and the authors of Symja have neither made nor approved it.

## Licence

GPL-3.0, see [LICENSE](LICENSE). A program that uses this library and is given to others has to be available under terms that fit the GPL.
