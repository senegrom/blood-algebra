# Writes the two tables of symbloo/steps, from the top folder.
# matrices.txt: matrices [A | B] in which many a zero does not look like one, those in tools/steps_inputs.txt and random ones, and behind each of them the tables of its steps by Gauss and Jordan. They are worked out by mpmath with 120 digits for some
# numbers in the places of the letters, without any algebra: an entry is zero if it is for all of them.   python tools/steps_table.py matrices [HOW_MANY SEED FILE]
# reference.txt: questions whether something is zero, and what Symja 3.2.0 says. It needs Java 21 or newer, and a folder with the jars of org.matheclipse:matheclipse-core:3.2.0 and of all that it rests on.   python tools/steps_table.py zeros FOLDER
import hashlib, random, re, sys
import mpmath as mp
from eval_table import write_table

mp.mp.dps = 120
POINTS = 6
SMALL = mp.mpf(10) ** -80

# The numbers for the letters: at the first point they are complex, at the others real of both signs or complex. Fractions, so that they are the same everywhere.
def value_of(name, point):
    r = random.Random(int(hashlib.sha256(f'{name} {point}'.encode()).hexdigest()[:12], 16))
    part = lambda: r.choice([-1, 1]) * r.randint(200, 2000)
    return (part(), part() if point % 2 == 0 else 0)
def number_of(pair): return mp.mpc(mp.mpf(pair[0]) / 1000, mp.mpf(pair[1]) / 1000)

def arg2(f, g): return lambda *a: f(a[0]) if len(a) == 1 else g(*a)
KNOWN = {'Sqrt': mp.sqrt, 'Exp': mp.exp, 'Log': arg2(mp.log, lambda b, x: mp.log(x) / mp.log(b)), 'Sin': mp.sin, 'Cos': mp.cos, 'Tan': mp.tan, 'Cot': mp.cot, 'Sec': mp.sec, 'Csc': mp.csc, 'Sinh': mp.sinh, 'Cosh': mp.cosh, 'Tanh': mp.tanh, 'Coth': mp.coth,
         'Sech': mp.sech, 'Csch': mp.csch, 'ArcSin': mp.asin, 'ArcCos': mp.acos, 'ArcTan': mp.atan, 'N': lambda x: x, 'Abs': abs, 'Gamma': mp.gamma, 'Erf': mp.erf, 'Pi': mp.pi, 'E': mp.e, 'GoldenRatio': mp.phi, 'I': mp.mpc(0, 1)}
class Unknown(dict):
    """The names in an expression at a point. What is called and not known has a number for every argument."""
    def __init__(self, point): self.point = point
    def __missing__(self, name):
        if name in KNOWN: return KNOWN[name]
        if name.startswith('call_'): return lambda x: number_of(value_of(name + mp.nstr(x, 20), self.point))
        return number_of(value_of(name, self.point))
def in_python(text):
    """The expression as Python reads it: exact numbers, and powers that are the principal ones."""
    text = re.sub(r'\b([fgh])\(', r'call_\1(', text).replace('^', '**')
    return re.sub(r'(?<![\w.])(\d+(?:\.\d*)?(?:e-?\d+)?)(?![\w.])', r'X("\1")', text)
def values(text):
    code, X = compile(in_python(text), text, 'eval'), lambda s: mp.mpc(s)
    row = []
    for p in range(POINTS):
        names = Unknown(p); names['X'] = X
        row.append(mp.mpc(eval(code, {'__builtins__': {}}, names)))
    return row

def steps(rows, n):
    """The tables behind the first one: a swap if the pivot is zero, clearing a column below it, then above, last pivot first, then dividing each pivot row."""
    width, tables, pivots, r = len(rows[0]), [], [], 0
    zero = lambda x: all(v == 0 for v in x)
    def less(x, a, y, b):
        out = []
        for u, v, w, z in zip(x, a, y, b):
            t = v * w / z
            d = u - t
            out.append(mp.mpc(0) if abs(d) <= SMALL * max(abs(u), abs(t)) else d)
        return out
    def clear(rows, targets, r, c):
        new = [row if i not in targets or zero(row[c]) else [[mp.mpc(0)] * POINTS if j <= c else less(row[j], row[c], rows[r][j], rows[r][c]) for j in range(width)] for i, row in enumerate(rows)]
        if any(a is not b for a, b in zip(new, rows)): tables.append(new)
        return new
    # What stands before the column that is cleared is zero already, below a pivot, or is not touched above it.
    def clear_above(rows, r, c):
        new = [row if i >= r or zero(row[c]) else [row[j] if j < c else [mp.mpc(0)] * POINTS if j == c else less(row[j], row[c], rows[r][j], rows[r][c]) for j in range(width)] for i, row in enumerate(rows)]
        if any(a is not b for a, b in zip(new, rows)): tables.append(new)
        return new
    for c in range(n):
        if r == n: break
        p = next((p for p in range(r, n) if not zero(rows[p][c])), None)
        if p is None: continue
        if p != r: rows = list(rows); rows[r], rows[p] = rows[p], rows[r]; tables.append(rows)
        rows = clear(rows, range(r + 1, n), r, c)
        pivots.append((r, c)); r += 1
    for r, c in reversed(pivots): rows = clear_above(rows, r, c)
    for r, c in pivots:
        if all(abs(v - 1) <= SMALL for v in rows[r][c]): continue
        rows = list(rows); rows[r] = [rows[r][j] if j < c else [v / w for v, w in zip(rows[r][j], rows[r][c])] for j in range(width)]
        tables.append(rows)
    return tables

def summary(rows):
    """Which entries are 0 and 1, and one number for all values at the first point, in which each has its share however large it is."""
    marks, total, k = '', mp.mpc(0), 0
    for row in rows:
        for x in row:
            k += 1
            marks += '0' if all(v == 0 for v in x) else '1' if all(abs(v - 1) <= SMALL for v in x) else 'x'
            total += k * x[0] / (1 + abs(x[0]))
    return marks + ' ' + ' '.join(re.sub(r'^-(0\.0+)$', r'\1', mp.nstr(mp.mpf(v), 12, min_fixed=-30, max_fixed=30)) for v in (total.real, total.imag))

R = random.Random()
pick, chance = lambda xs: R.choice(xs), lambda p: R.random() < p
def whole(most=6): return str(R.randint(-most, most))
def fraction(): return pick([whole(), whole(), f'{R.randint(-9, 9)}/{R.randint(2, 9)}'])
def decimal(): return pick([whole(), f'{pick(["", "-"])}{R.randint(0, 9)}.{R.randint(1, 99)}', '0.5', '1.25'])
def brackets(t): return f'({t})' if re.search(r'[-+*/]', t) else t
def letter(): return pick('abcxyz')
def polynomial():
    return pick([lambda: letter(), lambda: letter(), lambda: whole(), lambda: f'{letter()}+{R.randint(1, 5)}', lambda: f'{R.randint(2, 5)}*{letter()}', lambda: f'{letter()}*{letter()}', lambda: f'{letter()}^2', lambda: f'{letter()}-{letter()}', lambda: f'{letter()}^2-{R.randint(1, 4)}'])()
def quotient(): return pick([polynomial, polynomial, lambda: f'1/{letter()}', lambda: f'{letter()}/{letter()}', lambda: f'{letter()}/({letter()}+1)', lambda: f'1/({letter()}-{letter()}+3)'])()
def root(): return pick(['Sqrt(2)', 'Sqrt(3)', 'Sqrt(6)', '1+Sqrt(2)', 'Sqrt(2)+Sqrt(3)', 'Sqrt(5+2*Sqrt(6))', '2^(1/3)', '4^(1/3)', '1/Sqrt(2)', '(1+Sqrt(5))/2', 'Sqrt(8)', 'Sqrt(3)/3', '1', '0', '2', '-1', 'Sqrt(4+2*Sqrt(3))', 'Sqrt(3)+1'])
def complex_number(): return pick(['I', '-I', '1+I', '1-I', '2+3*I', '1', '0', '2', '-1', 'I/2', '1/2-I', '(1+I)/Sqrt(2)', 'Sqrt(2)', '(-1)^(1/3)', '1/2+I*Sqrt(3)/2', '(-1)^(1/4)'])
def constant(): return pick(['Pi', 'E', 'Log(2)', 'Log(3)', 'Log(6)', 'Log(2)+Log(3)', '2*Pi', '1/Pi', '1', '0', '2', 'Pi+1', 'Sin(1)', 'E^2', 'Pi^2', 'Log(4)'])
def function(): return pick(['Sin(x)', 'Cos(x)', '-Sin(x)', 'Tan(x)', '1/Cos(x)', 'E^x', 'E^(-x)', 'E^(2*x)', 'Log(x)', 'Sqrt(x)', 'Sqrt(x+1)', 'x', '1', '0', 'Sin(x)^2', 'Cos(x)^2', 'Sin(2*x)', '2*Sin(x)*Cos(x)', 'Sinh(x)', 'Cosh(x)', 'f(x)', 'Sin(y)', 'Cos(y)', 'Sin(x+y)', 'x*y', 'E^y', 'E^(x+y)', '1/(1+x)'])
def mixed(): return pick([polynomial, root, complex_number, constant, function, fraction])()
def with_decimals(): return pick([lambda: f'{pick(["0.5", "1.25", "2.5", "0.1"])}*{letter()}', lambda: f'{pick(["0.5", "1.5"])}*Pi', lambda: '1.5*Sqrt(2)', letter, decimal, whole, lambda: f'Sin({letter()})', lambda: f'{letter()}+0.25', lambda: 'Sqrt(2.0)', lambda: f'0.5*Pi*{letter()}'])()
# Two forms of the same, and in the end some that are the same for some values only.
SAME = [('Sin(x)^2', '1-Cos(x)^2'), ('(a+b)^2', 'a^2+2*a*b+b^2'), ('E^(x+y)', 'E^x*E^y'), ('Log(6)', 'Log(2)+Log(3)'), ('Sqrt(3+2*Sqrt(2))', '1+Sqrt(2)'), ('Cos(2*x)', '2*Cos(x)^2-1'), ('Tan(x)', 'Sin(x)/Cos(x)'), ('1/(1+Sqrt(2))', 'Sqrt(2)-1'), ('(1+I)^2', '2*I'), ('Cosh(x)', '(E^x+E^(-x))/2'),
        ('Sin(x+y)', 'Sin(x)*Cos(y)+Cos(x)*Sin(y)'), ('(x^2-1)/(x-1)', 'x+1'), ('Sqrt(x)^3', 'x*Sqrt(x)'), ('Sqrt(4+2*Sqrt(3))', '1+Sqrt(3)'), ('2^(1/3)*4^(1/3)', '2'), ('(-1)^(1/3)', '1/2+I*Sqrt(3)/2'), ('1/a-1/b', '(b-a)/(a*b)'), ('Log(4)', '2*Log(2)'), ('Sin(Pi/5)', 'Sqrt(10-2*Sqrt(5))/4'), ('Sqrt(x+1)^2', '1+x'), ('f(x+y)', 'f(y+x)'),
        ('E^(I*x)', 'Cos(x)+I*Sin(x)'), ('Sqrt(2)*Sqrt(3)', 'Sqrt(6)'), ('0.5*Pi', 'Pi/2'), ('1.5*Sqrt(2)', '3/Sqrt(2)'), ('0.1*x+0.2*x', '0.3*x'), ('Sqrt(x^2)', 'x'), ('Sqrt(x)*Sqrt(y)', 'Sqrt(x*y)'), ('Log(x^2)', '2*Log(x)'), ('Sqrt(-x)', 'I*Sqrt(x)'), ('Abs(x)', 'x')]
def disguised():
    """A matrix in which one row is a multiple of another one, in other forms"""
    n = pick([2, 2, 3])
    pairs = [pick(SAME) for _ in range(n)]
    factor, side = pick(['1', '2', 'x', 'a', 'Sqrt(2)', '-1', 'Cos(x)', 'I', '1/3']), R.randrange(2)
    rows = [[p[side] for p in pairs], [f'{factor}*({p[1 - side]})' for p in pairs]] + [[pick(['1', '0', 'x', 'a', '2', 'Sin(x)', 'Sqrt(2)']) for _ in range(n)] for _ in range(n - 2)]
    R.shuffle(rows)
    return ';'.join(x for i, row in enumerate(rows) for x in row + [str(int(i == j)) for j in range(n)])
def matrix():
    if chance(.25): return disguised()
    kind = pick([fraction, decimal, polynomial, polynomial, quotient, root, root, complex_number, constant, function, function, function, mixed, with_decimals])
    n = pick([2, 2, 3, 3, 3, 4]) if kind in (fraction, decimal, polynomial, root, complex_number) else pick([2, 2, 3])
    rows = [[kind() for _ in range(n)] for _ in range(n)]
    if chance(.4) and n > 1:
        # One row is made of others, so that there is a zero that nobody sees.
        to, one, two = R.randrange(n), R.randrange(n), R.randrange(n)
        u, v = brackets(kind()), brackets(whole(3))
        if to not in (one, two): rows[to] = [f'{u}*{brackets(rows[one][j])}+{v}*{brackets(rows[two][j])}' for j in range(n)]
    if chance(.2): rows[0][0] = '0'
    b = pick([lambda i, j: str(int(i == j)), lambda i, j: str(int(i == j)), lambda i, j: kind() if j == 0 else '0', lambda i, j: kind()])
    return ';'.join(x for i, row in enumerate(rows) for x in row + [b(i, j) for j in range(n)])

def line(entries):
    cells = entries.split(';')
    n = round((len(cells) / 2) ** .5)
    assert len(cells) == 2 * n * n, entries
    rows = [[values(cells[i * 2 * n + j]) for j in range(2 * n)] for i in range(n)]
    return '\t'.join([entries] + [summary(t) for t in steps(rows, n)])

# Questions about zeros: both sides of an identity, some of which do not hold for all values, and at times something small beside them.
def part(): return pick(['a', 'b', 'x', 'y', '2*a', 'x^2', 'a+1', 'Sqrt(2)', 'Pi', 'I', '3', '1/2', 'x/3', 'I*y', 'Sqrt(x)', 'E^x', 'a*b', 'Log(x)'])
def prime(): return pick(['2', '3', '5', '7', '11'])
def identity():
    u, v, w, n, m = brackets(part()), brackets(part()), brackets(part()), prime(), prime()
    k = str(int(n) * int(m))
    return pick([(f'({u}+{v})^2', f'{u}^2+2*{u}*{v}+{v}^2'), (f'({u}+{v})*({u}-{v})', f'{u}^2-{v}^2'), (f'1/{u}+1/{v}', f'({u}+{v})/({u}*{v})'), (f'({u}+{v})^3', f'{u}^3+3*{u}^2*{v}+3*{u}*{v}^2+{v}^3'), (f'{u}/{v}+{w}', f'({u}+{v}*{w})/{v}'),
        (f'Sin({u}+{v})', f'Sin({u})*Cos({v})+Cos({u})*Sin({v})'), (f'Cos({u}-{v})', f'Cos({u})*Cos({v})+Sin({u})*Sin({v})'), (f'{w}*Sin({u})^2+{w}*Cos({u})^2', w), (f'Cosh({u})^2-Sinh({u})^2', '1'), (f'Sin(2*{u})', f'2*Sin({u})*Cos({u})'), (f'1+Tan({u})^2', f'1/Cos({u})^2'),
        (f'E^({u}+{v})', f'E^{u}*E^{v}'), (f'Cosh({u})', f'(E^{u}+E^(-{u}))/2'), (f'Sin(3*{u})', f'3*Sin({u})-4*Sin({u})^3'), (f'Tanh({u})', f'(E^(2*{u})-1)/(E^(2*{u})+1)'), (f'Log({k})', f'Log({n})+Log({m})'), (f'Sqrt({int(n) + int(m)}+2*Sqrt({k}))', f'Sqrt({n})+Sqrt({m})'), (f'{n}^(1/3)*{m}^(1/3)', f'{k}^(1/3)'),
        (f'1/(Sqrt({n})+{w})', f'(Sqrt({n})-{w})/({n}-{w}^2)'), (f'Sqrt({u}^2)', u), (f'Sqrt({u})*Sqrt({v})', f'Sqrt({u}*{v})'), (f'Log({u}*{v})', f'Log({u})+Log({v})'), (f'(1+Sqrt({n}))^3', f'{1 + 3 * int(n)}+{3 + int(n)}*Sqrt({n})'), (f'ArcTan(1/{n})+ArcTan(1/{m})', f'ArcTan({int(n) + int(m)}/{int(k) - 1})')])
def question():
    a, b = identity()
    return f'PossibleZeroQ({a}-({b}){pick(["", "", "", "+1", "+x", "+1/10^20", "-a/1000", "+Sqrt(2)-7/5"])})'
def questions():
    lines, seen = [l for l in open('tools/steps_questions.txt', encoding='utf-8').read().split('\n') if l], set()
    R.seed(1)
    while len(seen) < 420: seen.add(question())
    return list(dict.fromkeys(lines + sorted(seen)))

if __name__ == '__main__':
    if sys.argv[1] == 'zeros': write_table(questions(), 'symbloo/steps/reference.txt', sys.argv[2]); sys.exit()
    how_many, seed, file = (int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]) if len(sys.argv) > 4 else (170, 1, 'symbloo/steps/matrices.txt')
    R.seed(seed)
    wanted = [l for l in open('tools/steps_inputs.txt', encoding='utf-8').read().split('\n') if l] if len(sys.argv) <= 4 else []
    out = []
    while len(out) < len(wanted) + how_many:
        entries = wanted[len(out)] if len(out) < len(wanted) else matrix()
        try: out.append(line(entries))
        except ZeroDivisionError: assert len(out) >= len(wanted), entries
    letters = sorted({n for l in out for n in re.findall(r'\b[fgh]\([\w+]+\)|\b[a-zA-Z]\w*\b(?!\()', l.split('\t')[0]) if n not in KNOWN})
    with open(file, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\t'.join(f'{n}={mp.nint(v.real * 1000)}/1000+I*{mp.nint(v.imag * 1000)}/1000'.replace('.0/', '/') for n in letters for v in [values(n)[0]]) + '\n' + '\n'.join(out) + '\n')
    print(len(out), 'matrices')
