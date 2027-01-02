# Writes symbloo/functions/values.txt, from the top folder: expressions without letters, and what they are worth by mpmath 1.3.0, with 60 decimal digits for each part. One that is 0 without looking like it has a 0 there.
import random
from mpmath import mp, mpf, mpc

r = random.Random(20261230)
pick, chance = r.choice, lambda p: r.random() < p

# An expression is its text and a function that works out its value anew, for as many digits as are asked for.
def num(p, q=1): return (f'({p}/{q})' if q != 1 else f'({p})' if p < 0 else str(p)), lambda: mpf(p) / q
def small(most=12):
    p, q = r.randint(1, most), pick([1, 1, 2, 3, 4, 5, 7, 10])
    return num(-p if chance(.35) else p, q)
CONSTANTS = [('Pi', lambda: +mp.pi), ('E', lambda: +mp.e), ('Sqrt(2)', lambda: mp.sqrt(2)), ('EulerGamma', lambda: +mp.euler), ('GoldenRatio', lambda: +mp.phi), ('Catalan', lambda: +mp.catalan), ('Degree', lambda: mp.pi / 180), ('Sqrt(3)', lambda: mp.sqrt(3))]
def two(sign, f): return lambda a, b: (f'({a[0]}{sign}{b[0]})', lambda: f(a[1](), b[1]()))
add, sub, mul = two('+', lambda x, y: x + y), two('-', lambda x, y: x - y), two('*', lambda x, y: x * y)
def div(a, b): return f'({a[0]}/{b[0]})', lambda: a[1]() / b[1]()
def power(a, p, q=1): return f'({a[0]}^({p}/{q}))' if q != 1 else f'({a[0]}^({p}))', lambda: mp.power(a[1](), mpf(p) / q)
def times_i(a): return f'(I*{a[0]})', lambda: mpc(0, 1) * a[1]()
def tiny(): n = r.randint(3, 60); return f'(10^(-{n}))', lambda: mpf(10) ** -n
def huge(): n = r.randint(3, 12); return f'(10^{n})', lambda: mpf(10) ** n

def real(depth=2):
    if depth == 0 or chance(.35): return small() if chance(.6) else pick(CONSTANTS)
    a, b = real(depth - 1), real(depth - 1)
    return pick([lambda: add(a, b), lambda: sub(a, b), lambda: mul(a, b), lambda: power(('Abs(' + a[0] + ')', lambda: abs(a[1]())), r.randint(1, 5), pick([2, 3, 4])), lambda: power(a, r.randint(2, 4))])()
def value(depth=2): return real(depth) if chance(.55) else add(real(depth - 1), times_i(real(depth - 1))) if chance(.75) else times_i(real(depth - 1))

ONE = mpf(1)
def sign(z): return z / abs(z) if z else mpf(0)
def arg(z): return mp.arg(z)
FUNCTIONS = {
    'Sin': mp.sin, 'Cos': mp.cos, 'Tan': mp.tan, 'Cot': mp.cot, 'Sec': mp.sec, 'Csc': mp.csc, 'Sinh': mp.sinh, 'Cosh': mp.cosh, 'Tanh': mp.tanh, 'Coth': mp.coth, 'Sech': mp.sech, 'Csch': mp.csch,
    'ArcSin': mp.asin, 'ArcCos': mp.acos, 'ArcTan': mp.atan, 'ArcCot': lambda z: mp.atan(1 / z), 'ArcSec': lambda z: mp.acos(1 / z), 'ArcCsc': lambda z: mp.asin(1 / z),
    'ArcSinh': mp.asinh, 'ArcCosh': mp.acosh, 'ArcTanh': mp.atanh, 'ArcCoth': lambda z: mp.atanh(1 / z), 'ArcSech': lambda z: mp.acosh(1 / z), 'ArcCsch': lambda z: mp.asinh(1 / z),
    'Log': mp.log, 'Exp': mp.exp, 'Abs': abs, 'Sign': sign, 'Re': mp.re, 'Im': mp.im, 'Conjugate': mp.conj, 'Arg': arg, 'Sinc': mp.sinc}
def call(name, a): return f'{name}({a[0]})', lambda: FUNCTIONS[name](a[1]())
def any_function(a): return call(pick(list(FUNCTIONS)), a)

def nearly_zero():
    """Parts of a sum that nearly cancel, or an argument that is nearly where a function is 0, 1 or infinite."""
    n = r.randint(1, 9)
    return pick([
        lambda: call(pick(['Sin', 'Cos', 'Tan', 'Cot', 'Sec', 'Csc']), add(mul(num(n, pick([1, 2])), CONSTANTS[0]), tiny())),
        lambda: call(pick(['Log', 'ArcCos', 'ArcSin', 'ArcTanh', 'ArcCosh', 'ArcSec', 'ArcSech', 'ArcCoth']), add(num(1), tiny())), lambda: call(pick(['Log', 'ArcCos', 'ArcSin', 'ArcTanh', 'ArcCosh', 'ArcSec', 'ArcSech', 'ArcCoth']), sub(num(1), tiny())),
        lambda: call(pick(['ArcTan', 'ArcCot', 'ArcSinh', 'ArcTanh', 'ArcCsch', 'ArcCoth', 'Log']), add(times_i(num(1)), tiny())), lambda: call(pick(['Sin', 'Tan', 'Sinh', 'ArcSin', 'ArcTan', 'Sinc', 'Coth', 'Log', 'ArcCsch']), tiny()),
        lambda: sub(call('Cos', tiny()), num(1)), lambda: sub(call('Tanh', num(r.randint(5, 60))), num(1)), lambda: sub(call('ArcTan', huge()), div(CONSTANTS[0], num(2))), lambda: sub(call('Exp', tiny()), num(1)),
        lambda: call(pick(['Sin', 'Cos', 'Tan']), mul(num(r.randint(1, 99)), huge())), lambda: sub(power(add(power(huge(), 2), num(n)), 1, 2), huge()),
        # Beside a cut, on one side of it or on the other.
        lambda: call(pick(['Log', 'ArcSin', 'ArcCos', 'ArcCosh', 'ArcTanh', 'ArcSec', 'ArcCsc', 'ArcSech', 'ArcCoth']), add(num(pick([-3, -2, 2, 3, -5]), pick([1, 1, 7])), mul(num(pick([1, -1])), times_i(tiny())))),
        lambda: call(pick(['ArcTan', 'ArcSinh', 'ArcCot', 'ArcCsch']), add(times_i(num(pick([-3, -2, 2, 3]), pick([1, 1, 7]))), mul(num(pick([1, -1])), tiny()))),
        lambda: power(add(num(-n), mul(num(pick([1, -1])), times_i(tiny()))), r.randint(1, 5), pick([2, 3, 5]))])()
def on_cut():
    x = num(pick([-1, 1]) * r.randint(1, 9), pick([1, 1, 1, 10, 7]))
    return call(pick(['Log', 'ArcSin', 'ArcCos', 'ArcCosh', 'ArcTanh', 'ArcSec', 'ArcCsc', 'ArcSech', 'ArcCoth', 'ArcTan', 'ArcSinh', 'ArcCot', 'ArcCsch', 'Arg', 'Sign']), x if chance(.6) else times_i(x))
def equal():
    """Two sides of an identity: their difference is 0."""
    a, b = value(1), value(1)
    sin, cos, exp, log = (lambda n: lambda x: call(n, x))('Sin'), (lambda n: lambda x: call(n, x))('Cos'), (lambda n: lambda x: call(n, x))('Exp'), (lambda n: lambda x: call(n, x))('Log')
    p, q = num(r.randint(2, 30)), num(r.randint(2, 30))
    return pick([
        lambda: sub(sin(add(a, b)), add(mul(sin(a), cos(b)), mul(cos(a), sin(b)))), lambda: sub(exp(add(a, b)), mul(exp(a), exp(b))), lambda: sub(power(add(a, b), 2), add(add(power(a, 2), power(b, 2)), mul(num(2), mul(a, b)))),
        lambda: sub(log(mul(p, q)), add(log(p), log(q))), lambda: sub(add(power(p, 1, 2), power(q, 1, 2)), power(add(add(p, q), mul(num(2), power(mul(p, q), 1, 2))), 1, 2)), lambda: sub(add(power(call('Tan', a), 2), num(1)), div(num(1), power(cos(a), 2))),
        lambda: sub(call('Cosh', add(a, a)), add(num(1), mul(num(2), power(call('Sinh', a), 2)))), lambda: sub(call('ArcTan', num(1, 2)), sub(div(CONSTANTS[0], num(4)), call('ArcTan', num(1, 3))))])()

def digits(x):
    """60 digits, all of which are right."""
    return mp.nstr(x, 60, strip_zeros=True, min_fixed=1, max_fixed=0) if x else '0'
def worth(f):
    """Its value with more and more digits, until two in a row are the same. What gets smaller each time is taken for 0."""
    last = None
    for prec in (400, 700, 1300, 2500):
        mp.prec = prec
        try: z = mpc(f())
        except (ZeroDivisionError, OverflowError, ValueError): return None
        now = [z.real, z.imag]
        if not all(mp.isfinite(x) and abs(x) < mpf(10) ** 4000 for x in now): return None
        if last:
            same = [abs(a - b) <= abs(b) * mpf(2) ** -230 for a, b in zip(last, now)]
            vanishing = [abs(b) <= abs(a) * mpf(2) ** -100 and abs(b) < max(abs(z), ONE) * mpf(2) ** (-.7 * prec) for a, b in zip(last, now)]
            if all(s or v for s, v in zip(same, vanishing)): return [digits(x) if s else '0' for x, s in zip(now, same)]
        last = now
    return None

lines, seen = [], set()
for kind, many in ((lambda: value(3), 200), (lambda: any_function(value(2)), 700), (lambda: any_function(any_function(value(1))), 200), (lambda: add(any_function(value(1)), mul(any_function(value(1)), any_function(value(1)))), 150), (nearly_zero, 350), (on_cut, 200), (equal, 120)):
    left = many
    while left:
        text, f = kind()
        if text in seen: continue
        seen.add(text)
        parts = worth(f)
        if parts: lines.append('\t'.join([text] + parts)); left -= 1
open('symbloo/functions/values.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(lines) + '\n')
print(len(lines), 'lines')
