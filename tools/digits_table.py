# Writes symbloo/digits/reference.txt, from the top folder: what mpmath gives for real and complex numbers of all sizes. The table is from mpmath 1.3.0, with Python 3.14.
# A number is written as a hexadecimal whole number and a power of 2, "-1f@-3" for -31/8. Results have 540 binary digits, for tests with up to 500.
import random
from fractions import Fraction as F
from mpmath import mp, mpf, mpc, libmp

r = random.Random(20261229)
out = []
WANTED = 540

def exact(man, exp=0): return mp.make_mpf(libmp.from_man_exp(man, exp))
def rounded(x, bits): return mp.make_mpf(libmp.mpf_pos(x._mpf_, bits, 'n'))
def parts(z): return [z.real, z.imag] if isinstance(z, mpc) else [z]
def text(x):
    sign, man, exp, _ = x._mpf_
    return f'{"-" * sign}{int(man):x}@{exp}' if man else '0'

def number(size, bits=0):
    """A random number from 2^(size - 1) to 2^size, with a random sign and so many digits."""
    bits = bits or r.choice((1, 3, 10, 53, 53, 170, 500))
    return exact((r.getrandbits(bits) | 1 | 1 << bits - 1) * r.choice((1, -1)), size - bits)
def positive(x): return exact(x._mpf_[1], x._mpf_[2])
def negative(x): return exact(-x._mpf_[1], x._mpf_[2])
def near(f, bits=0):
    """The number with so many digits that is nearest to a value, so that something is nearly 0 there."""
    mp.prec = 3000
    return rounded(f(), bits or r.choice((53, 170, 500)))

def value(f, args):
    """f(args) with 540 digits in every part: with more and more digits, until two results in a row are the same as far as that."""
    last = None
    for prec in (900, 1500, 2600, 5000, 10000, 20000, 40000):
        mp.prec = prec
        now = parts(f(*args))
        if not all(mp.isfinite(x) for x in now): return ['none']
        if last and all(a == b or b and abs(a - b) <= mp.ldexp(abs(b), -WANTED - 20) for a, b in zip(last, now)): return [text(rounded(x, WANTED)) for x in now]
        last = now
    return None
def case(name, f, *args):
    """A line with what f makes of the numbers, or `none` where it has no value."""
    try: result = value(f, args)
    except (ValueError, ZeroDivisionError): result = ['none']
    if result is None: print('left out, mpmath is not sure:', name, *(mp.nstr(a, 8) for a in args))
    else: out.append(' '.join([name] + [text(p) for a in args for p in parts(a)] + ['='] + result))

# Arithmetic, where the nearest number is asked for: how many digits, two numbers, and their sum, difference, product and quotient.
def fraction(x):
    sign, man, exp, _ = x._mpf_
    return (-1) ** sign * int(man) * F(2) ** exp
def nearest(x, bits):
    """The number with so many digits that is nearest to a fraction, and of two that are as near the even one."""
    if not x: return exact(0)
    size = abs(x.numerator).bit_length() - x.denominator.bit_length()
    if abs(x) >= F(2) ** size: size += 1
    return exact(round(x * F(2) ** (bits - size)), size - bits)
for i in range(300):
    bits, size = r.choice((1, 2, 10, 53, 100, 170, 500)), r.randrange(-80, 80)
    # Any two; a sum that nearly cancels; one that is halfway between two numbers but for something far behind.
    a = number(size, bits + 1 if i % 4 == 3 else 0)
    if i % 4 < 2: b = number(r.randrange(-80, 80))
    elif i % 4 == 2: sign, man, exp, _ = a._mpf_; b = exact((1, -1)[1 - sign] * int(man) + r.choice((1, -1)), exp) or exact(1)
    else: b = number(size - r.choice((bits - 1, bits, bits + 1, bits + 2, bits + 3, bits + 4, bits + 5, 700)))
    x, y = fraction(a), fraction(b)
    out.append(' '.join(['arithmetic', str(bits), text(a), text(b), '='] + [text(nearest(z, bits)) for z in (x + y, x - y, x * y, x / y)]))

# Decimal texts: how many digits, the number, its first digits and which power of 10 the first of them counts.
def decimal(x, digits):
    top = 0
    while abs(x) >= F(10) ** (top + 1): top += 1
    while abs(x) < F(10) ** top: top -= 1
    n = round(x * F(10) ** (digits - 1 - top))
    return (n, top) if abs(n) < 10 ** digits else (n // 10, top + 1)
some = [(number(r.choice((-3000, -100, -20, -3, 0, 1, 2, 5, 60, 300, 2000))), r.choice((1, 2, 4, 16, 17, 30, 50, 150))) for _ in range(120)]
some += [(exact(n, e), digits) for n, e in ((1, -1), (5, -1), (-7, -1), (25, 0), (35, 0), (125, -3), (99995, 0), (999995, -1), (1, 100), (1, -100), (3, 4000)) for digits in (1, 4, 50)]
for digits in (1, 5, 17, 30):   # all but halfway between two texts
    for _ in range(5): some.append((nearest(F(2 * r.randrange(10 ** (digits - 1), 10 ** digits) + 1, 2) * F(10) ** r.randrange(-40, 40), r.choice((400, 600, 900))), digits))
for x, digits in some:
    n, top = decimal(fraction(x), digits)
    out.append(f'decimal {digits} {text(x)} = {n} {top}')

# The constants, one after the other.
for name, constant in (('pi', mp.pi), ('e', mp.e), ('ln2', mp.ln2), ('ln10', mp.ln10), ('euler_gamma', mp.euler), ('catalan', mp.catalan), ('golden_ratio', mp.phi)):
    mp.prec = 2300; x = +constant; mp.prec = 4000
    assert abs(constant - x) < mp.ldexp(x, -2250)
    out.append(f'constant {name} = {text(rounded(x, 2200))}')

# Real functions, at numbers of all sizes and where something in them gets close to 0.
tiny_to_large = [number(s) for s in (-3000, -700, -249, -200, -84, -60, -49, -25, -20, -9, -8, -7, -4, -2, -1, 0, 0, 0, 1, 1, 1, 2, 2, 3, 5, 8) for _ in (1, 2)]
halves = [number(s, 500) for s in (-27, -28, -51, -52, -86, -87, -251, -252) for _ in (1, 2)]   # where the square of x is just too small to count
for x in tiny_to_large + halves + [number(s) for s in (12, 20, 30, 36, 38, 39)] + [near(lambda: n * mp.ln2) for n in (1, -1, 5, 1000)]: case('exp', mp.exp, x)
for x in tiny_to_large + [number(s) for s in (30, 1000, 100000, -100000, 1 << 39)] + [exact(n) for n in (0, 1, 2, 3, 5, 10, 255, 1 << 70)] + \
    [exact((1 << k) + s, -k) for k in (3, 6, 7, 8, 9, 10, 30, 52, 100, 300, 699) for s in (1, -1)]: case('ln', mp.ln, positive(x))
quarters = [near(lambda: n * mp.pi / 2) for n in (1, 2, 3, 4, 5, 6, 7, 8, 1000, 1001, 10 ** 20 + 3, 10 ** 100) for _ in (1, 2)] + [near(lambda: n * mp.pi / 4) for n in (1, -1, 3, 5)]
for x in tiny_to_large + quarters + [number(s) for s in (30, 60, 400, 3000, 20000)]: case('sin_cos', lambda x: mpc(mp.sin(x), mp.cos(x)), x); case('tan', mp.tan, x)
for x in tiny_to_large + [number(s) for s in (30, 700, 3000)] + [exact(n) for n in (0, 1, -1)]: case('atan', mp.atan, x)
for x in tiny_to_large + [number(s) for s in (12, 20, 30)]: case('sinh_cosh', lambda x: mpc(mp.sinh(x), mp.cosh(x)), x); case('tanh', mp.tanh, x)
for _ in range(60): case('atan2', mp.atan2, number(r.choice((-700, -30, -2, 0, 0, 1, 30))), number(r.choice((-700, -30, -2, 0, 0, 1, 30))))
for y, x in ((0, 1), (0, -1), (1, 0), (-1, 0), (0, 0), (1, 1), (-1, 1), (1, -1), (-1, -1)): case('atan2', mp.atan2, exact(y), exact(x))
for n in (1, 2, 3, 4, 5, 7, 20, 1000, 10 ** 9):
    for x in [number(s) for s in (-700, -3, 0, 1, 2, 300)] + [exact(k) for k in (0, 1, 3 ** 10, 10 ** 15)]: case('root', lambda x, n: mp.root(x, int(n)), positive(x), exact(n))
for n in (0, 1, 2, 3, 10, 77, 1000, 10 ** 6, 10 ** 12 + 1, -1, -2, -3, -1000):
    for x in [number(s) for s in (0, 1, 1)] + [exact(k) for k in (0, 1, -1)] + ([number(-20), number(5), exact(3)] if n < 10 ** 9 else []): case('power', lambda x, n: mp.power(x, int(n)), x, exact(n))
for x in [number(s) for s in (-3000, -100, -1, 0, 1, 2, 64, 500, 3001)] + [exact(n) for n in (0, 1, 2, 4, 9, 10 ** 30)]: case('sqrt', mp.sqrt, positive(x))

# Complex functions: numbers of all sizes, on the axes, at the branch points and the cuts and beside them, and where a part of the result gets close to 0.
def at(re, im): return mp.make_mpc((re._mpf_, im._mpf_))
sizes = (-700, -40, -9, -8, -2, 0, 0, 0, 1, 1, 2, 3)
anywhere = [at(number(r.choice(sizes)), number(r.choice(sizes))) for _ in range(36)]
on_axes = [z for x in [number(s) for s in (-700, -9, 0, 1, 3)] + [exact(n) for n in (1, -1, 2, -2)] for z in (at(x, exact(0)), at(exact(0), x))]
beside = [z for x in (exact(1), exact(-1), exact(2), exact(-2)) for e in (number(-10), number(-60), number(-300)) for z in (at(x, e), at(e, x))]
beside += [at(exact((1 << k) + s, -k), t) for k in (9, 60, 200) for s in (1, -1) for t in (exact(0), number(-20), number(-150))]
circle = [at(near(lambda: mp.cos(t)), near(lambda: mp.sin(t))) for t in (0.1, 0.7, 1.5, 2, 3, -1, -3)]   # |z| is close to 1
for name, f in (('c_abs', mp.fabs), ('c_arg', mp.arg), ('c_sqrt', mp.sqrt), ('c_ln', mp.ln)):
    for z in anywhere + on_axes + beside[::3] + circle + [at(exact(0), exact(0)), at(number(3000), number(2990)), at(number(-100000), number(-100000))]: case(name, f, z)
def quarter(n=1): return near(lambda: n * mp.pi / 2)
for name in ('exp', 'sin', 'cos', 'tan', 'sinh', 'cosh', 'tanh'):
    turned = [at(quarter(), number(-30)), at(number(-30), quarter()), at(quarter(6), number(0)), at(number(0), quarter(-1)), at(quarter(), exact(0)), at(exact(0), quarter())]
    for z in anywhere + on_axes[:10] + turned + [at(number(8), number(8)), at(number(-3000), number(-3000))]: case('c_' + name, getattr(mp, name), z)
for name in ('asin', 'acos', 'atan', 'asinh', 'acosh', 'atanh'):
    for z in anywhere + on_axes + beside + circle[:3] + [at(number(300), number(300)), at(number(300), number(-300)), at(number(-300), number(300))]: case('c_' + name, getattr(mp, name), z)

# Powers and roots
for z in anywhere[:12] + on_axes[8:] + [at(exact(0), exact(0))]:
    for n in (3, 5, 64): case('c_root', lambda z, n: mp.root(z, int(n)), z, exact(n))
exponents = [at(number(s), number(t)) for s, t in ((0, 0), (1, 1), (-8, 3), (3, -8), (-60, -60))]
exponents += [at(exact(n, e), exact(0)) for n, e in ((1, -1), (-3, -1), (1, 0), (-1, 0), (2, 0), (7, 0), (-12, 0), (5, -2))]
exponents += [at(exact(0), exact(1)), at(exact(0), exact(-3, -1)), at(near(lambda: mpf(1) / 3), exact(0))]
for z in anywhere[12:20] + circle[:2] + [at(exact(a), exact(b)) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1), (3, 0), (-3, 0), (0, 2), (1, 1), (-1, 1), (2, -2))]:
    for e in r.sample(exponents, 6) + [exponents[5], exponents[13]]: case('c_pow', mp.power, z, e)
one_and_i = at(exact(1), exact(1))
for z, n in ((one_and_i, 1000), (one_and_i, 1001), (at(exact(1), exact(2)), 1000), (at(number(1), number(-30)), 10 ** 6), (circle[1], 10 ** 6), (circle[2], -77), (at(exact(0), exact(3)), 10)):
    case('c_pow', mp.power, z, at(exact(n), exact(0)))
case('c_pow', mp.power, at(exact(0), exact(0)), at(exact(1, -1), exact(0)))
for bits in (53, 170, 500):   # a part of the result is nearly 0
    for a, n in ((lambda: mp.sqrt(3), 3), (lambda: 1 + mp.sqrt(2), 4), (lambda: mp.sqrt(3), 12)): case('c_pow', mp.power, at(near(a, bits), exact(1)), at(exact(n), exact(0)))
    for z in (at(number(1), number(0)), at(number(0), number(2)), at(number(-1), number(-2))):
        case('c_pow', mp.power, z, at(near(lambda: mp.pi / 2 / mp.arg(z), bits), exact(0)))
        case('c_pow', mp.power, z, at(exact(1), near(lambda: -mp.arg(z) / mp.ln(abs(z)), bits)))

# The gamma function, also at its poles, close to them, and close to the zeros of its logarithm; and the error function
reals = [exact(n, e) for n, e in ((1, 0), (2, 0), (3, 0), (24, 0), (171, 0), (1000, 0), (1, -1), (-1, -1), (5, -1), (-7, -1), (0, 0), (-1, 0), (-5, 0))]
reals += [number(s) for s in (-700, -30, -2, 0, 0, 1, 1, 2, 3, 5, 7, 10, 20)]
reals += [exact((n << 90) + k, -90) for n in (1, 2, -1, -2, -3) for k in (1, -1, 1 << 60)]
points = [at(number(s), number(t)) for s in (-300, -9, 0, 1, 3, 5, 8) for t in (-300, -9, 0, 2, 5, 8)]
points += [at(exact(n), number(s)) for n in (1, 2, 0, -1, -4) for s in (-150, -12)] + [at(exact(0), number(s)) for s in (0, 4, 7)]
points += [at(side(number(s)), number(t)) for s, t in ((1, 14), (4, 30), (14, 14)) for side in (positive, negative)]
for z in [at(x, exact(0)) for x in reals] + points: case('c_gamma', mp.gamma, z); case('c_ln_gamma', mp.loggamma, z)
for z in [at(number(60), number(50)), at(number(400), number(300)), at(exact(7), number(60))]: case('c_ln_gamma', mp.loggamma, z)
small = [at(number(s), number(t)) for s in (-300, -9, 0, 1, 2, 3, 4) for t in (-300, -9, 0, 1, 2, 3, 4)] + [at(exact(0), number(s)) for s in (-300, -2, 1, 3, 4, 5)]
zeros = [(lambda f=f, z=z: mp.findroot(f, z)) for f, z in ((mp.erf, 1.45 + 1.88j), (mp.erf, 2.24 + 2.62j), (mp.erfc, -1.35 + 1.99j), (mp.erfc, -2.18 + 2.69j))]
small += [at(near(lambda: z().real, bits), near(lambda: z().imag, bits)) for z in zeros for bits in (53, 170, 500)]
small += [at(number(3, 500), im) for im in (exact(0), exact(0), exact(0), number(1, 500), number(2, 500), number(-3, 500))]
reals = [number(s) for s in (-700, -9, -1, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 6)] + [exact(n) for n in (0, 1, -1, 5, 12, 13, -13, 20, 27, 100, 10000)]
for z in [at(x, exact(0)) for x in reals] + small: case('c_erf', mp.erf, z); case('c_erfc', mp.erfc, z)

# Where a part of the result is nearly 0 beside a larger one: the logarithm of gamma on the negative axis where |gamma| is 1, and close to 1 and 2 where its two leading terms cancel;
# powers of numbers just beside an axis, and halfway between two; erfc far left of 0, where mpmath itself does not see the imaginary part.
for bits in (53, 170, 500):
    for guess in (-2.457, -2.747, -3.955): case('c_ln_gamma', mp.loggamma, at(near(lambda: mp.findroot(lambda x: mp.re(mp.loggamma(x)), guess), bits), exact(0)))
for n in (1, 2):
    for size in (-90, -130, -530):
        d = number(size, 30)
        case('c_ln_gamma', mp.loggamma, at(exact(n) + near(lambda: d * d * (mp.pi ** 2 / 12 - mpf(n - 1) / 2) / (n - 1 - mp.euler), 40), d))
for size in (-300, -700):
    for z in (at(exact(-3), number(size)), at(exact(3), number(size)), at(number(size), exact(5)), at(number(size), exact(-7)), at(exact(2) + number(size, 20), exact(2)), at(exact(-5) + number(size, 20), exact(5))):
        for n, e in ((5, 0), (-2, 0), (8, 0), (5, -1), (-9, -2)): case('c_pow', mp.power, z, at(exact(n, e), exact(0)))
for size in (-12, -25, -40):
    for n in (7, -12): case('c_pow', mp.power, at(number(1, 500), number(size, 500)), at(exact(n), exact(0)))
for size in (10, 20, 30):
    case('c_pow', mp.power, at(number(1), number(0)), at(number(size, 53), number(size - 5, 53)))
    case('c_pow', mp.power, at(positive(number(1)), exact(0)), at(number(size, 53), exact(0)))
for x, y in ((-3, 1), (-7, 6), (-30, -2), (-45, 1), (-512, 4)): case('c_erfc', lambda z: 2 - mp.erfc(-z), at(exact(x), exact(y)))
for bits in (14, 18, 22, 26, 40):   # not so close to 0 that it is noticed at once
    for a, n in ((lambda: mp.sqrt(3), 3), (lambda: 1 + mp.sqrt(2), 4), (lambda: mp.sqrt(3), 12)): case('c_pow', mp.power, at(near(a, bits), exact(1)), at(exact(n), exact(0)))
    for z in zeros[:2]: case('c_erf', mp.erf, at(near(lambda: z().real, bits), near(lambda: z().imag, bits)))
    for z in zeros[2:]: case('c_erfc', mp.erfc, at(near(lambda: z().real, bits), near(lambda: z().imag, bits)))
    for guess in (2.4, 5.2): case('c_gamma', mp.gamma, at(near(lambda: mp.findroot(lambda x: mp.im(mp.gamma(mpc(x, 2)) ** 2), guess), bits), exact(2)))
    for guess in (0.9, 3.0): case('c_ln_gamma', mp.loggamma, at(near(lambda: mp.findroot(lambda x: mp.im(mp.loggamma(mpc(x, 2)) ** 2), guess), bits), exact(2)))
for z in (at(positive(number(33, 90)), exact(0)), at(negative(number(33, 90)), exact(0)), at(positive(number(33, 90)), number(30)), at(negative(number(20)), number(33))): case('c_gamma', mp.gamma, z)

open('symbloo/digits/reference.txt', 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
print(len(out), 'lines', sum(map(len, out)) // 1024, 'KB')
