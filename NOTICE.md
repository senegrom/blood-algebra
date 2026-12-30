# What comes from others

This library is a work of its own, but parts of it come from these. Each file that does says so at its top.

## Symja

<https://github.com/axkr/symja_android_library>, Copyright (C) 2009-2026 the Symja team, Axel Kramer and others. The parts used here are under the GNU Lesser General Public License, version 3, which allows them to be used under the GNU General
Public License, version 3, as they are here.

- `algebra/term/names.txt`: the names of the functions and what they do with their arguments.

Changed in 2026: written anew in Blood. This is not Symja, and its authors have neither made nor approved it.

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
