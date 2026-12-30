# What comes from others

This library is a work of its own, but parts of it come from these. Each file that does says so at its top.

## Symja

<https://github.com/axkr/symja_android_library>, Copyright (C) 2009-2026 the Symja team, Axel Kramer and others. The parts used here are under the GNU Lesser General Public License, version 3, which allows them to be used under the GNU General
Public License, version 3, as they are here.

- `algebra/term/names.txt`: the names of the functions and what they do with their arguments.
- `algebra/term/operators.blood`: the operators and how tightly they bind, after `OperatorTable.java` and `Precedence.java`.
- `algebra/term/read.blood`: reading, after `Scanner.java`, `ExprParser.java` and `ExprParserFactory.java`, Copyright 2005-2024 Axel Kramer. At their tops these three say that they are under the Apache License, Version 2.0, of which
  [a copy](licences/Apache-2.0.txt) is here.
- `algebra/term/write.blood`: writing, after `OutputFormFactory.java`, `DoubleToMMA.java` and `AlgebraUtil.java`.
- `algebra/term/order.blood`: the order of expressions, after the `compareTo` methods of `AbstractAST.java`, `Symbol.java` and the numbers.
- `algebra/term/reference.txt`: many of the inputs in it are from Symja's own tests, and what it answers is Symja's.
- `algebra/eval/evaluate.blood`: what a call and its arguments go through, after `EvalEngine.java` and `EvalAttributes.java`.
- `algebra/eval/sums.blood`, `products.blood` and `powers.blood`: what sums, products and powers become by themselves, after `PlusOp.java`, `TimesOp.java` and the classes `Times` and `Power` of `Arithmetic.java`.
- `algebra/eval/compare.blood`: comparing, after `BooleanFunctions.java`.
- `algebra/eval/define.blood`: which definition is tried first, after `RuleGenerality.java`.
- `tools/eval_inputs.txt` and `algebra/eval/reference.txt`: many of the inputs are from Symja's own tests, most of them in `LowercaseTestCase.java`, and the answers are Symja's.

Changed in 2026: written anew in Blood, and much shorter. This is not Symja, and its authors have neither made nor approved it.

## mpmath

<https://github.com/mpmath/mpmath>, Copyright (c) 2005-2026 Fredrik Johansson and mpmath contributors, under the BSD-3-Clause licence below, which allows it to be used under the GNU General Public License, version 3.

- `algebra/digits/real.blood`: the form of the numbers, and how they are rounded, added, divided and raised to powers (`mpmath/libmp/libmpf.py`).
- `algebra/digits/constants.blood` and `elementary.blood`: the series for the constants, the reductions and the series for exponentials and angles (`libelefun.py`, `gammazeta.py`).
- `algebra/digits/complex.blood`, `gamma.blood` and `erf.blood`: which formula is good where (`libmpc.py`, `gammazeta.py`, `libhyper.py`).
- `algebra/digits/reference.txt`: numbers that mpmath has worked out, for the tests.

Changed in 2026: written anew in Blood, and much shorter. The numbers are rounded to the nearest one only. Logarithms and arc tangents start from those of doubles instead of tables, sines are tripled, the arc functions of complex numbers
are made by W. Kahan's formulas, their powers from the nearest eighth of a circle, the gamma function always by Stirling's series, and wherever a part of a complex result comes out short it is worked out again with more digits.

    Copyright (c) 2005-2026 Fredrik Johansson and mpmath contributors

    All rights reserved.

    Redistribution and use in source and binary forms, with or without
    modification, are permitted provided that the following conditions are met:

      a. Redistributions of source code must retain the above copyright notice,
         this list of conditions and the following disclaimer.
      b. Redistributions in binary form must reproduce the above copyright
         notice, this list of conditions and the following disclaimer in the
         documentation and/or other materials provided with the distribution.
      c. Neither the name of the copyright holder nor the names of its
         contributors may be used to endorse or promote products derived
         from this software without specific prior written permission.

    THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
    AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
    IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE
    ARE DISCLAIMED. IN NO EVENT SHALL THE REGENTS OR CONTRIBUTORS BE LIABLE FOR
    ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
    DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
    SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
    CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT
    LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY
    OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH
    DAMAGE.

## SymPy

<https://www.sympy.org>, Copyright (c) 2006-2023 SymPy Development Team, under the BSD 3-Clause License, whose text stands below.

- `algebra/poly/factor.blood`: how what stands before the highest powers of a polynomial is given out to its factors follows `sympy/polys/factortools.py`, which follows Paul Wang.

Changed in 2026: written anew in Blood. The table `algebra/poly/reference.txt` is what SymPy has worked out, by `tools/poly_table.py`.

    Copyright (c) 2006-2023 SymPy Development Team

    All rights reserved.

    Redistribution and use in source and binary forms, with or without
    modification, are permitted provided that the following conditions are met:

      a. Redistributions of source code must retain the above copyright notice,
         this list of conditions and the following disclaimer.
      b. Redistributions in binary form must reproduce the above copyright
         notice, this list of conditions and the following disclaimer in the
         documentation and/or other materials provided with the distribution.
      c. Neither the name of SymPy nor the names of its contributors
         may be used to endorse or promote products derived from this software
         without specific prior written permission.


    THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
    AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
    IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE
    ARE DISCLAIMED. IN NO EVENT SHALL THE REGENTS OR CONTRIBUTORS BE LIABLE FOR
    ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
    DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
    SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
    CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT
    LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY
    OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH
    DAMAGE.
