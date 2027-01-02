# Writes symbloo/integers/values.txt, from the top folder: the values of special functions for fractions and complex ones, as mpmath 1.3 gives them with 60 digits: the expression, its real and its imaginary part.
import pathlib, random
from mpmath import mp, mpf, mpc
import mpmath as m

mp.dps = 80
R = random.Random(20261230)
pick = R.choice

def number(least, most, q=12):
    """A fraction between two numbers, as a text and as a number."""
    d = R.randint(1, q); n = R.randint(int(least * d), int(most * d))
    return (f'{n}/{d}' if n % d else str(n // d)), mpf(n) / d
def around(least, most, wide):
    """The same with an imaginary part."""
    (a, x), (b, y) = number(least, most), number(-wide, wide)
    return f'{a}+({b})*I', mpc(x, y)
def small(*all): n = pick(all); return str(n), mpf(n)

def is_pole(x): return x.imag == 0 and x.real <= 0 and x.real == int(x.real)
wide, near, above, unit = (lambda: number(-12, 12)), (lambda: number(-3, 3)), (lambda: number(.1, 12)), (lambda: number(-.99, .99))
halves = lambda: number(-9, 9, 1) if R.random() < .3 else (lambda n: (f'{n}/2', mpf(n) / 2))(2 * R.randint(-4, 4) + 1)
plane, large, huge = (lambda: around(-6, 6, 6)), (lambda: number(20, 300, 5)), (lambda: number(1000, 10 ** R.randint(4, 15), 3))
def catalan(n): return 4 ** n * m.gamma(n + .5) / (m.sqrt(m.pi) * m.gamma(n + 2))
def subfactorial(n): return m.gammainc(n + 1, -1) / m.e
def lucas(n): return m.phi ** n + m.cos(m.pi * n) / m.phi ** n
def part_of_beta(z, a, b): return m.betainc(a, b, 0, z)
def at_pole(f, which):
    """The same function, but nothing where this number is a pole of the gamma function that is hidden by rounding or stands on both sides."""
    def g(*x):
        z = mpc(which(*x))
        if abs(z - round(z.real)) < 1e-40 and z.real < .5: raise ValueError
        return f(*x)
    return g
def harmonic(n, r): return m.zeta(r) - m.zeta(r, n + 1)
def shifted_zeta(s, a):
    """What Mathematica calls Zeta: numbers below 0 count by their size."""
    k = max(0, int(m.floor(-a)) + 1)
    return sum(abs(a + i) ** -s for i in range(k)) + m.zeta(s, a + k)

# The name, the function, where its arguments come from, and how often.
KINDS = [
    ('Gamma', m.gamma, [wide], 14), ('Gamma', m.gamma, [plane], 10), ('Gamma', m.gamma, [large], 4), ('Gamma', m.gammainc, [near, above], 14), ('Gamma', m.gammainc, [lambda: small(0, -1, -2, -5), above], 10), ('Gamma', m.gammainc, [near, large], 6), ('Gamma', m.gammainc, [plane, plane], 10),
    ('LogGamma', m.loggamma, [above], 10), ('LogGamma', m.loggamma, [plane], 8), ('PolyGamma', m.psi, [lambda: small(0, 0, 1, 2, 5), wide], 16), ('PolyGamma', m.psi, [lambda: small(0, 1, 3), plane], 10), ('PolyGamma', m.psi, [lambda: small(0, 1, 4), large], 4),
    ('Beta', m.beta, [above, wide], 10), ('Beta', lambda z, a, b: m.betainc(a, b, 0, z), [lambda: number(.05, .95), above, above], 12), ('Factorial', m.factorial, [wide], 8), ('Factorial2', m.fac2, [wide], 10), ('Binomial', m.binomial, [wide, wide], 12), ('Pochhammer', m.rf, [above, wide], 8), ('CatalanNumber', catalan, [above], 6), ('Subfactorial', subfactorial, [above], 6),
    ('Erf', m.erf, [wide], 8), ('Erf', m.erf, [plane], 8), ('Erfc', m.erfc, [wide], 8), ('Erfc', m.erfc, [large], 3), ('Erfi', m.erfi, [wide], 8), ('Erfi', m.erfi, [plane], 6), ('InverseErf', m.erfinv, [unit], 10), ('InverseErfc', lambda x: m.erfinv(1 - x), [lambda: number(.01, 1.99, 300)], 10),
    ('Zeta', m.zeta, [wide], 14), ('Zeta', m.zeta, [plane], 10), ('Zeta', m.zeta, [lambda: around(0, 1, 30)], 5), ('Zeta', m.zeta, [large], 4), ('HurwitzZeta', m.zeta, [wide, above], 14), ('Zeta', shifted_zeta, [above, wide], 10), ('HarmonicNumber', m.harmonic, [wide], 8), ('HarmonicNumber', harmonic, [above, near], 8),
    ('ExpIntegralEi', m.ei, [wide], 10), ('ExpIntegralEi', m.ei, [plane], 10), ('ExpIntegralEi', m.ei, [large], 4), ('ExpIntegralE', m.expint, [wide, above], 10), ('LogIntegral', m.li, [above], 10), ('LogIntegral', m.li, [plane], 6),
    ('SinIntegral', m.si, [wide], 8), ('SinIntegral', m.si, [large], 5), ('SinIntegral', m.si, [plane], 8), ('CosIntegral', m.ci, [wide], 8), ('CosIntegral', m.ci, [large], 5), ('CosIntegral', m.ci, [plane], 8), ('SinhIntegral', m.shi, [wide], 6), ('CoshIntegral', m.chi, [wide], 6), ('CoshIntegral', m.chi, [plane], 6),
    ('FresnelC', m.fresnelc, [wide], 8), ('FresnelC', m.fresnelc, [plane], 6), ('FresnelS', m.fresnels, [wide], 8), ('FresnelS', m.fresnels, [large], 4), ('FresnelS', m.fresnels, [plane], 6),
    ('ProductLog', m.lambertw, [wide], 12), ('ProductLog', m.lambertw, [plane], 10), ('ProductLog', m.lambertw, [large], 4), ('ProductLog', lambda k, z: m.lambertw(z, int(k)), [lambda: small(-3, -2, -1, 1, 2, 7), wide], 12), ('ProductLog', lambda k, z: m.lambertw(z, int(k)), [lambda: small(-1, 1, 2), plane], 10), ('ProductLog', lambda k, z: m.lambertw(z, int(k)), [lambda: small(-1), lambda: number(-.36, -.01, 100)], 8),
    ('BesselJ', m.besselj, [near, above], 10), ('BesselJ', m.besselj, [lambda: small(0, 1, 2, 7), wide], 10), ('BesselJ', m.besselj, [lambda: small(0, 1, 5), large], 5), ('BesselJ', m.besselj, [near, plane], 8), ('BesselJ', m.besselj, [near, huge], 6), ('BesselJ', m.besselj, [near, lambda: around(-400, 400, 400)], 8), ('BesselY', m.bessely, [near, huge], 6), ('BesselY', m.bessely, [near, above], 8), ('BesselY', m.bessely, [lambda: small(0, 1, 2, 5), above], 10), ('BesselY', m.bessely, [lambda: small(0, 3), large], 4),
    ('BesselI', m.besseli, [near, above], 8), ('BesselI', m.besseli, [lambda: small(0, 1, 4), wide], 8), ('BesselI', m.besseli, [near, lambda: number(300, 900)], 3), ('BesselK', m.besselk, [near, above], 8), ('BesselK', m.besselk, [lambda: small(0, 1, 4), above], 10), ('BesselK', m.besselk, [lambda: small(0, 1), large], 4), ('BesselK', m.besselk, [near, plane], 6), ('BesselK', m.besselk, [near, lambda: around(-400, 400, 400)], 5),
    ('EllipticK', m.ellipk, [lambda: number(-12, .99)], 8), ('EllipticE', m.ellipe, [lambda: number(-12, .99)], 8), ('EllipticK', m.ellipk, [plane], 6), ('EllipticE', m.ellipe, [plane], 6),
    ('LegendreP', lambda n, x: m.legenp(n, 0, x), [near, unit], 10), ('ChebyshevT', m.chebyt, [near, unit], 8), ('ChebyshevU', m.chebyu, [near, unit], 8), ('HermiteH', m.hermite, [near, near], 12), ('LaguerreL', lambda n, x: m.laguerre(n, 0, x), [near, near], 8), ('LaguerreL', m.laguerre, [above, above, near], 8), ('Fibonacci', m.fib, [wide], 8), ('LucasL', lucas, [wide], 6),
    # where a series in the argument itself is of no use
    ('Beta', part_of_beta, [wide, near, near], 12), ('Beta', part_of_beta, [plane, near, lambda: small(-2, -1, 0, 1, 2)], 8), ('LegendreP', lambda n, x: m.legenp(n, 0, x), [near, wide], 12), ('LegendreP', lambda n, x: m.legenp(n, 0, x), [halves, plane], 10),
    ('LegendreP', m.legenp, [near, lambda: small(-2, -1, 1, 2, 3), wide], 12), ('LegendreP', m.legenp, [near, near, plane], 10), ('GegenbauerC', at_pole(m.gegenbauer, lambda n, a, x: n + 2 * a), [near, near, wide], 10), ('GegenbauerC', at_pole(m.gegenbauer, lambda n, a, x: n + 2 * a), [near, above, plane], 6),
    ('Beta', m.beta, [huge, near], 6), ('Binomial', at_pole(m.binomial, lambda n, k: n + 1), [near, huge], 8), ('Pochhammer', m.rf, [huge, near], 6), ('HurwitzZeta', m.zeta, [lambda: number(1.1, 5), huge], 6), ('HermiteH', m.hermite, [near, lambda: number(-40, 40)], 10), ('LaguerreL', lambda n, x: m.laguerre(n, 0, x), [near, lambda: number(-900, 200)], 8),
    ('SinIntegral', m.si, [lambda: number(0, .1, 900)], 3), ('SinhIntegral', m.shi, [large], 3), ('HarmonicNumber', m.harmonic, [lambda: number(0, .01, 9000)], 3),
    ('EllipticE', m.ellipe, [wide, lambda: number(-9, .99)], 8), ('EllipticE', m.ellipe, [plane, plane], 6), ('EllipticE', m.ellipe, [near, lambda: number(1.01, 9)], 4), ('EllipticF', m.ellipf, [wide, lambda: number(-9, .99)], 8), ('EllipticF', m.ellipf, [plane, plane], 6),
    ('EllipticPi', m.ellippi, [lambda: number(-9, .99), lambda: number(-9, .99)], 6), ('EllipticPi', m.ellippi, [lambda: number(-9, .99), near, lambda: number(-9, .99)], 8),
]

lines = {}
for name, f, args, many in KINDS:
    done = 0
    while done < many:
        given = [a() for a in args]
        text = f'{name}({",".join(t for t, _ in given)})'
        # Poles, and what mpmath has no value for or only a doubtful one.
        try: y = mpc(f(*[x for _, x in given]))
        except (ValueError, ZeroDivisionError, m.libmp.NoConvergence, NotImplementedError): continue
        if text in lines or not m.isfinite(y) or y == 0: continue
        mp.dps = 110
        z = mpc(f(*[mpc(m.mpmathify(mpf(x.real)), x.imag) if isinstance(x, mpc) else x for _, x in given]))
        mp.dps = 80
        if abs(z - y) > abs(y) * mpf(10) ** -62: continue
        part = lambda x: '0' if abs(x) < abs(y) * mpf(10) ** -60 else m.nstr(x, 60, min_fixed=0, max_fixed=0)
        lines[text] = f'{text}\t{part(y.real)}\t{part(y.imag)}'
        done += 1
pathlib.Path('symbloo/integers/values.txt').write_text('\n'.join(lines.values()) + '\n', encoding='utf-8', newline='\n')
print(len(lines), 'lines')
