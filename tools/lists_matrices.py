# Writes symbloo/lists/matrices.txt, from the top folder: random matrices and systems of equations, and behind each call what SymPy 1.14 makes of it.   python tools/lists_matrices.py
import itertools, pathlib, random
from sympy import I, Matrix, Poly, Rational, Symbol, cancel, eye, expand, groebner, oo, simplify, solve, sqrt, symbols, together

R = random.Random(20270101)
pick, chance = R.choice, lambda p: R.random() < p
a, b, t, x, y = symbols('a b t x y')

def whole(): return R.randint(-6, 6)
def fraction(): return Rational(R.randint(-9, 9), R.randint(1, 6))
def polynomial(): return pick([a, b, x, x + 1, a * x, a - b, x**2, 1, 2, 0, 0, -1, a + 2])
def root(): return pick([sqrt(2), 1, 0, 1 + sqrt(2), -1, 2, I, 1 - I, 2 * sqrt(2), sqrt(3)])
def quotient(): return pick([1 / x, 1 / (x + 1), x / (x - 1), 1, 0, x, 2, a / x, Rational(1, 2)])
def matrix(m, n, of, rank=None):
    """A random one, or one in which only so many rows do not follow from the others."""
    if rank is None or rank >= min(m, n): return Matrix(m, n, lambda i, j: of())
    return Matrix(m, rank, lambda i, j: R.randint(-3, 3)) * Matrix(rank, n, lambda i, j: of())

def text(v):
    """As it is typed."""
    if isinstance(v, (list, tuple)): return '{' + ','.join(map(text, v)) + '}'
    if isinstance(v, Matrix) or hasattr(v, 'tolist'): return text(v.tolist())
    return str(v).replace('**', '^').replace('sqrt', 'Sqrt').replace(' ', '')

def lines():
    for of, many, most in ((whole, 60, 6), (fraction, 40, 5), (polynomial, 45, 4), (root, 35, 3), (quotient, 25, 3)):
        short = of in (whole, fraction)
        # The same quotient in one form, for the tests only ask whether the difference is 0.
        plain = (lambda v: v) if short else (lambda v: cancel(together(expand(v)))) if of is not root else simplify
        for _ in range(many):
            n = R.randint(2, most)
            m, low = matrix(n, n, of), matrix(R.randint(2, most), R.randint(2, most + 1), of, R.randint(1, 3) if chance(.7) else None)
            yield f'Det({text(m)})', plain(m.det(method='berkowitz'))
            yield f'CharacteristicPolynomial({text(m)},t)', expand((m - t * eye(n)).det(method='berkowitz'))
            if of is root: continue
            yield f'RowReduce({text(low)})', low.applyfunc(plain).rref(simplify=True)[0].applyfunc(plain)
            yield f'MatrixRank({text(low)})', low.rank(simplify=True)
            if plain(m.det(method='berkowitz')) != 0:
                yield f'Inverse({text(m)})', (m.adjugate() / m.det(method='berkowitz')).applyfunc(plain)
                v = matrix(n, 1, of)
                yield f'LinearSolve({text(m)},{text(list(v))})', list((m.adjugate() * v / m.det(method='berkowitz')).applyfunc(plain))
            if short: yield f'MatrixPower({text(m)},{(e := R.randint(2, 7))})', m**e
    # Systems of two equations of a low degree: how many solutions they have, each counted once.
    while_few = 0
    while while_few < 60:
        p, q = (sum(R.randint(-3, 3) * x**i * y**j for i, j in itertools.product(range(3), repeat=2) if i + j < 3) for _ in range(2))
        if not (p.has(x) and q.has(y)): continue
        g = groebner([p, q], x, y, order='lex')
        if not g.is_zero_dimensional or 1 in g.exprs: continue
        last = Poly(g.exprs[-1], y)
        # If each y has one x, the zeros of the last polynomial are all there are.
        if Poly(g.exprs[0], x).degree() != 1 or last.sqf_part().degree() > 4 or len(g.exprs) != 2: continue
        while_few += 1
        yield f'Length(Solve({{{text(p)}==0,{text(q)}==0}},{{x,y}}))', last.sqf_part().degree()

if __name__ == '__main__':
    rows = [f'{call}\t{text(value)}\n' for call, value in lines()]
    pathlib.Path('symbloo/lists/matrices.txt').write_text(''.join(rows), encoding='utf-8', newline='\n')
    print(len(rows), 'lines,', sum(map(len, rows)) // 1024, 'KB')
