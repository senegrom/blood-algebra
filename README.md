# blood-algebra

Exact algebra for the language [Blood](https://blood-lang.org), in the manner of [Symja](https://github.com/axkr/symja_android_library): with fractions, letters, roots and functions, and without rounding. `1/3+1/6` is
`1/2`, `(a^2-b^2)/(a-b)` is `a+b`, `Sqrt(8)` is `2*Sqrt(2)`, and `Sin(Pi/6)` is `1/2`.

**That is the goal, and the foundation of it is there.** What works already, and what comes:

| Part | State |
| --- | --- |
| Whole numbers of any size, and fractions | works |
| Polynomials with several letters, their common divisors, their irreducible factors and their quotients | works |
| Numbers with many digits, also complex ones, and their functions | works |
| Expressions: reading, writing and ordering them | works |
| Expressions: working them out, with definitions, patterns and rules; sums, products and powers of numbers, letters, roots, `I`, `Pi` and `E` | works |
| Sines, exponentials, logarithms and their relatives in expressions | next |
| `Expand`, `Together`, `Factor`, `Simplify` | next |
| Lists, determinants, equations; number theory | next |
| Derivatives, simple integrals, limits, sums | after that |
| The search for a zero that does not look like one | after that |

The first aim is a matrix whose entries are such expressions, solved step by step without missing a hidden zero. How far it goes from there is open. There is no release yet, and names can still change.

## Use

An expression is read, worked out and written by a `Kernel`, which also keeps the definitions:

    let k = algebra.Kernel.new()
    for line in ["f(x_) := x^2", "f(1/3) + Sqrt(8)", "x + y /. x -> 3"] {
        std.sys.Stdio.write_out("${k.write(k.evaluate(k.read(line)?)?)}\n")?    // Null, then 1/9+2*Sqrt(2), then 3+y
    }

The parts below that are of use by themselves:

    let x = algebra.Fraction.parse("1/3")?.add(algebra.Fraction.small(1, 6))    // 1/2

    let (a, b) = (algebra.Poly.letter(0, 2), algebra.Poly.letter(1, 2))
    let q = algebra.Ratio.of(a.mul(a)?.sub(b.mul(b)?), a.sub(b))?    // (a^2-b^2)/(a-b), so a+b above the line and 1 below it

    // The gamma function of 1/2+3*I with 170 binary digits
    let g = algebra.Complex { re: algebra.Real.small(1, -1), im: algebra.Real.small(3) }.gamma(170)

It needs Blood 0.0.25 and nothing else, neither files nor the network. `blood check` and `blood test` work in the top folder.

## How it is proven

Every part is held against other programs that have been in use for years, on numbers and expressions of all kinds, and against laws that need no other program: a common divisor divides both, a fraction times its inverse is 1.

| Part | Held against | Lines | Written by |
| --- | --- | --- | --- |
| Whole numbers and fractions | Python | 1,579 | `tools/number_table.py` |
| Polynomials | SymPy 1.14 | 1,475 | `tools/poly_table.py` |
| Numbers with many digits | mpmath 1.3 | 3,391 | `tools/digits_table.py` |
| Reading, writing, order | Symja 3.2.0 | 11,837 | `tools/term_table.py` |
| Working out | Symja 3.2.0 | 10,123 | `tools/eval_table.py` |

Of the last ones more than 9 of 10 are the same letter by letter. The others are listed in `algebra/eval/differs.txt`, each with its reason: mostly another form of the same value, and some where Symja 3.2.0 is wrong.

After each part was built, somebody else tried to break it, with some hundred thousand more random cases and with faults planted on purpose. What was found is repaired, each with a test.

[DESIGN.md](DESIGN.md) says how the library is built, and in which order.

It is written by Claude, an AI. That is one more reason to check everything against something else.

## Where it comes from

Parts are written after Symja, by Axel Kramer and others, which its licence allows under the GPL, after [mpmath](https://mpmath.org), and after [SymPy](https://www.sympy.org). Every file of that kind says so at its top, and
[NOTICE.md](NOTICE.md) names the authors and what comes from them.

This is a work of its own. It is not Symja, and the authors of Symja have neither made nor approved it.

## Licence

GPL-3.0, see [LICENSE](LICENSE). A program that uses this library and is given to others has to be available under terms that fit the GPL.
