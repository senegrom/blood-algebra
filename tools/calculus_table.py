# Writes symbloo/calculus/reference.txt, from the top folder: the inputs in tools/calculus_inputs.txt and random ones, and behind each of them what Symja 3.2.0 makes of it. Then symbloo/calculus/values.txt: numbers by mpmath for inputs of the same kinds.
# It needs mpmath, Java 21 or newer, and a folder with the jars of org.matheclipse:matheclipse-core:3.2.0 and of all that it rests on:   python tools/calculus_table.py FOLDER
import pathlib, random, re, sys
import mpmath as mp
from eval_table import write_table

R = random.Random(20261230)
pick, chance = R.choice, lambda p: R.random() < p

def signed(parts):
    """The parts as a sum, with a minus between them where one begins with it."""
    return '+'.join(parts).replace('+-', '-')
def number(most=5):
    n = R.randint(1, most)
    return -n if chance(.3) else n
def times(c, x): return x if c == 1 else f'-{x}' if c == -1 else f'{c}*{x}'
def polynomial(most=3, x='x'):
    powers = sorted(R.sample(range(most + 1), R.randint(2, most + 1) if most > 1 else 2), reverse=True)
    return signed([str(number()) if e == 0 else times(number(), x if e == 1 else f'{x}^{e}') for e in powers])
def linear(x='x'): return pick([f'{R.randint(2, 4)}*{x}', f'{x}{number():+d}', f'{R.randint(2, 3)}*{x}{number():+d}', f'{x}/{R.randint(2, 3)}'])
def function(inner): return pick([f'Sin({inner})', f'Cos({inner})', f'E^({inner})', f'Log({inner})', f'Sqrt({inner})', f'({inner})^{R.randint(2, 4)}', f'Tan({inner})', f'ArcTan({inner})', f'1/({inner})', f'Sinh({inner})'])
def tree(depth=2):
    if depth == 0: return pick(['x', 'x', linear(), polynomial(2)])
    return pick([lambda: function(tree(depth - 1)), lambda: function(tree(depth - 1)), lambda: f'({tree(depth - 1)})*({tree(depth - 1)})', lambda: f'({tree(depth - 1)})/({tree(depth - 1)})', lambda: f'({tree(depth - 1)})+({tree(depth - 1)})'])()

def derivative():
    return pick([lambda: f'D({tree()},x)', lambda: f'D({tree()},x)', lambda: f'D({tree(1)},{{x,{R.randint(2, 3)}}})', lambda: f'D(x^{R.randint(1, 4)}*{function("a*x")},x)', lambda: f'D(f({tree(1)}),x)', lambda: f'D({function("x*y")},x,y)', lambda: f'D({function(linear())}*{function("x")},x)'])()
def product_of_linear(many): return '*'.join(f'({f})' + pick(['', '', '', '^2']) for f in dict.fromkeys(pick(['x', f'x{number():+d}', f'x{number():+d}', f'2*x{number():+d}']) for _ in range(many)))
def quotient():
    below = pick([lambda: product_of_linear(2), lambda: product_of_linear(2), lambda: product_of_linear(3), lambda: f'(x^2{number(4):+d})', lambda: f'(x^2{pick(["+x+1", "-x+1", "+2*x+2", "+2*x+5", "-4*x+5", "+x-1"])})', lambda: f'({pick(["x", "x+1", "x-2"])})*(x^2+{pick([1, 2, 4])})', lambda: '(x^2+a^2)', lambda: '(a*x+b)'])()
    return f'{pick(["1", "1", "x", "(x+1)", "x^2", f"({polynomial(2)})"])}/({below})'
def of_angles():
    v = pick(['x', 'x', 'x', '2*x', '3*x', 'a*x'])
    return pick([lambda: f'Sin({v})^{R.randint(1, 5)}', lambda: f'Cos({v})^{R.randint(1, 5)}', lambda: f'Sin({v})^{R.randint(1, 4)}*Cos({v})^{R.randint(1, 4)}', lambda: f'Tan({v})^{R.randint(1, 4)}', lambda: f'Sec({v})^{R.randint(1, 4)}', lambda: f'Csc({v})^{R.randint(1, 4)}', lambda: f'Sin({R.randint(1, 4)}*x)*Cos({R.randint(1, 4)}*x)', lambda: f'Sin({v})^{R.randint(1, 3)}/Cos({v})^{R.randint(1, 3)}'])()
def by_parts():
    p = pick(['x', 'x', 'x^2', 'x^3', '(x+1)', '(x^2-2*x)', '(2*x-3)'])
    return pick([lambda: f'{p}*E^({pick(["x", "-x", "2*x", "-3*x", "a*x"])})', lambda: f'{p}*{pick(["Sin", "Cos"])}({pick(["x", "2*x", "3*x+1", "a*x"])})', lambda: f'{p}*Log({pick(["x", "x", "2*x"])})', lambda: f'x^{number(3)}*Log(x)', lambda: f'Log(x)^{R.randint(1, 3)}', lambda: f'E^({pick(["x", "2*x", "-x"])})*{pick(["Sin", "Cos"])}({pick(["x", "2*x", "3*x"])})'])()
def by_substitution():
    g, dg = pick([('x^2', 'x'), ('x^2+1', 'x'), ('x^3', 'x^2'), ('x^3-2', 'x^2'), ('Sin(x)', 'Cos(x)'), ('Cos(x)', 'Sin(x)'), ('Log(x)', '1/x'), ('E^x', 'E^x'), ('x^2+x', '(2*x+1)'), ('Sqrt(x)', '1/Sqrt(x)'), ('1/x', '1/x^2')])
    return f'{dg}*{pick([f"E^({g})", f"Sin({g})", f"Cos({g})", f"({g})^{R.randint(2, 5)}", f"Sqrt({g})", f"1/({g})^{R.randint(1, 3)}"])}'
def with_roots():
    return pick([lambda: f'{pick(["x", "1", "x^2", "1/x"])}*Sqrt({pick(["x+1", "2*x+3", "x-2", "1-x"])})', lambda: f'{pick(["x", "1", "x^2"])}/Sqrt({pick(["x+1", "2*x+3", "3-2*x"])})', lambda: f'{pick(["1", "x", "x^2"])}/Sqrt({pick(["1-x^2", "4-x^2", "x^2+1", "x^2+9", "x^2-1", "x^2+2*x+2"])})', lambda: f'{pick(["1", "x", "x^3"])}*Sqrt({pick(["1-x^2", "9-x^2", "x^2+1", "x^2+4"])})', lambda: f'x^({R.randint(1, 7)}/{pick([2, 3, 4])})', lambda: f'({polynomial(2)})/Sqrt(x)', lambda: f'1/({pick(["1+Sqrt(x)", "x+Sqrt(x)", "1+x^(1/3)"])})'])()
def integrand(): return pick([lambda: polynomial(4), quotient, quotient, of_angles, by_parts, by_substitution, with_roots, lambda: f'({linear()})^{pick([-3, -2, -1, 2, 3, 5])}', lambda: f'{pick(["Sin", "Cos", "Tan", "Log", "Sinh", "Cosh", "ArcTan", "ArcSin", "E^"])}({linear()})'])()
def integral(): return f'Integrate({integrand()},x)'
def between():
    return pick([lambda: f'Integrate({polynomial(3)},{{x,{R.randint(-3, 0)},{R.randint(1, 3)}}})', lambda: f'Integrate({pick(["Sin(x)", "Cos(x)", "x*Sin(x)", "Sin(x)^2", "x*Cos(x)", "Sin(2*x)", "Cos(x)^2"])},{{x,0,{pick(["Pi", "Pi/2", "2*Pi", "Pi/4"])}}})', lambda: f'Integrate({pick(["E^x", "x*E^x", "E^(-x)", "x^2*E^x", "E^(2*x)"])},{{x,0,{pick(["1", "2", "a", "Log(2)"])}}})', lambda: f'Integrate({pick(["1/x", "Log(x)", "1/x^2", "Sqrt(x)", "x*Log(x)", "1/(x*(x+1))"])},{{x,1,{pick(["2", "3", "E", "4"])}}})',
                 lambda: f'Integrate({pick(["1/(1+x^2)", "1/(4+x^2)", "x/(1+x^2)", "1/(1+x)^2", "Sqrt(1-x^2)", "x*Sqrt(1-x^2)", "ArcTan(x)"])},{{x,0,1}})', lambda: f'Integrate({pick(["E^(-x)", "x*E^(-x)", "x^3*E^(-x)", "1/(1+x^2)", "1/(1+x)^2", "E^(-x)*Sin(x)", "E^(-x^2)", "x*E^(-x^2)", "E^(-3*x)"])},{{x,0,Infinity}})', lambda: f'Integrate({polynomial(2)},{{x,a,b}})'])()
def limit():
    a = R.randint(-3, 3)
    root = lambda: f'(x{-a:+d})' if a else 'x'
    return pick([lambda: f'Limit(({root()}*({polynomial(1)}))/({root()}*({polynomial(1)})),x->{a})', lambda: f'Limit(({polynomial(3)})/({polynomial(3)}),x->Infinity)', lambda: f'Limit(({polynomial(2)})/({polynomial(3)}),x->-Infinity)', lambda: f'Limit({pick(["Sin", "Tan", "ArcTan", "ArcSin", "Sinh"])}({R.randint(1, 5)}*x)/{pick(["x", "(2*x)", "Sin(3*x)"])},x->0)',
                 lambda: f'Limit((E^({number()}*x)-1)/{pick(["x", "Sin(x)", "(2*x)"])},x->0)', lambda: f'Limit((1{number():+d}/x)^({R.randint(1, 3)}*x),x->Infinity)', lambda: f'Limit(x^{R.randint(1, 5)}*E^(-{R.randint(1, 3)}*x),x->Infinity)', lambda: f'Limit(Log(x)^{R.randint(1, 3)}/x^{pick(["1", "2", "(1/2)"])},x->Infinity)', lambda: f'Limit(x^{R.randint(1, 3)}*Log(x),x->0)',
                 lambda: f'Limit((1-Cos({R.randint(1, 4)}*x))/x^{pick([1, 2])},x->0)', lambda: f'Limit(Sqrt(x^2{number():+d}*x)-x,x->Infinity)', lambda: f'Limit((Sqrt(x{number():+d})-Sqrt(x)),x->Infinity)', lambda: f'Limit(({polynomial(2)}),x->{a})', lambda: f'Limit((1+{R.randint(1, 4)}*x)^(1/x),x->0)'])()
def series():
    f = pick(['Sin(x)', 'Cos(x)', 'E^x', 'Log(1+x)', '1/(1-x)', 'Sqrt(1+x)', 'ArcTan(x)', 'Tan(x)', '1/(1+x^2)', 'Sinh(x)', '(1+x)^(1/3)'])
    n = R.randint(2, 6)
    return pick([lambda: f'Series({f},{{x,0,{n}}})', lambda: f'Series({f}*{pick(["x", "E^x", "Cos(x)", "(1+x)", "1/x"])},{{x,0,{n}}})', lambda: f'Series({pick(["E^x", "1/x", "Log(x)", "Sqrt(x)", "Sin(x)", "x^3"])},{{x,{pick(["1", "2", "a"])},{R.randint(1, 4)}}})', lambda: f'Taylor({f},{{x,0,{n}}})', lambda: f'SeriesCoefficient({f},{{x,0,{n}}})', lambda: f'Series({pick(["E", "2"])}^({pick(["2*x", "-x", "x^2", "a*x"])}),{{x,0,{n}}})'])()
def summed():
    p = lambda: pick(['k', 'k^2', 'k^3', '(2*k-1)', 'k*(k+1)', '(k^2-k)', '(3*k+2)', '(a*k+b)', 'k^4'])
    return pick([lambda: f'Sum({p()},{{k,{pick(["1", "1", "0"])},{pick(["n", "n", "n-1"])}}})', lambda: f'Sum({p()},{{k,1,{R.randint(3, 12)}}})', lambda: f'Sum({pick(["2^k", "3^k", "q^k", "(1/2)^k"])},{{k,0,n}})', lambda: f'Sum({pick(["1/k^2", "1/k^4", "(1/2)^k", "(1/3)^k", "x^k/k!", "1/k!", "1/k^3"])},{{k,{pick(["1", "1", "2"])},Infinity}})', lambda: f'Sum({pick(["f(k)", "1/k", "x^k/k!"])},{{k,1,{R.randint(2, 6)}}})', lambda: f'Product({pick(["k", "2*k", "k^2", "a", "2^k", "x^k", "k+a"])},{{k,1,{pick(["n", str(R.randint(2, 6))])}}})'])()

KINDS = [(derivative, 420), (integral, 700), (between, 200), (limit, 420), (series, 200), (summed, 110)]

# Symja 3.2.0 does not come back from these.
ENDLESS = {'Limit(Tan(5*x)/Sin(3*x),x->0)'}
# These take too long for a test that is not built for speed.
LONG = {'Limit(Erf(x+I),x->Infinity)', 'Integrate(Exp(2*Exp(I*t)),{t,0,2*Pi})', 'Integrate(Exp(Exp(I*t))/(3-Exp(I*t)),{t,0,2*Pi})',
        'Integrate(x^2/(1-x^2+x^2*Sqrt(1-x^2)),x)', 'Integrate(y*BesselK(0,y),{y,0,2})', 'Integrate(Log(x^2+Sqrt(1-x^2)),x)',
        'Integrate(x^2/(x^2+Sqrt(1-x^2)),x)', 'Integrate(1/(c+d*Sin(x))^2,{x,0,2*Pi},Assumptions->c>d>0)', 'Integrate(1/(c+d*Cos(x))^3,{x,-Pi,Pi},Assumptions->c>d>0)',
        'Integrate(1/(c+d*Cos(x))^2,{x,0,2*Pi},Assumptions->c>d>0)', 'Integrate((Cos(c*x)-Cos(d*x))/x^2,{x,0,Infinity},Assumptions->c>0&&d>0)'}

def inputs():
    lines = pathlib.Path('tools/calculus_inputs.txt').read_text(encoding='utf-8').rstrip('\n').split('\n')
    for kind, many in KINDS:
        seen, tries = set(), 0
        while len(seen) < many and tries < 50 * many: seen.add(kind()); tries += 1
        lines += sorted(seen)
    return [x for x in dict.fromkeys(lines) if x not in ENDLESS | LONG]

# What mpmath says to inputs of the same kinds, by numbers alone.
NAMES = {'Sqrt': mp.sqrt, 'Log': mp.log, 'Sin': mp.sin, 'Cos': mp.cos, 'Tan': mp.tan, 'Cot': mp.cot, 'Sec': mp.sec, 'Csc': mp.csc, 'Sinh': mp.sinh, 'Cosh': mp.cosh, 'ArcSin': mp.asin, 'ArcTan': mp.atan, 'Csch': mp.csch, 'E': mp.e}
def as_function(text):
    code = compile(re.sub(r'(?<![\w.])(\d+)(?![\w.])', r'mpf(\1)', text.replace('^', '**')), text, 'eval')
    return lambda x: eval(code, {'__builtins__': {}, 'mpf': mp.mpf}, dict(NAMES, x=x))
def slope():
    f = tree()
    return f'D({f},x)/.x->5/16', mp.diff(as_function(f), mp.mpf(5) / 16)
def area():
    """An integral from 1/4 to 3/4, if the function has no pole there: then both ways to divide the interval say the same."""
    f = integrand().replace('a', '(5/4)') if chance(.8) else tree()
    f = re.sub(r'\bb\b', '(3/4)', f).replace('T(5/4)n', 'Tan').replace('t(5/4)', 'ta')
    one, other = (mp.quad(as_function(f), [mp.mpf(p) / 24 for p in places]) for places in ([6, 18], [6, 11, 18]))
    if abs(one - other) > mp.mpf(10) ** -25 * (1 + abs(one)): raise ValueError('a pole')
    return f'Integrate({f},{{x,1/4,3/4}})', one
def coefficient():
    f, n = tree(1), R.randint(1, 5)
    return f'SeriesCoefficient({f},{{x,1/3,{n}}})', mp.taylor(as_function(f), mp.mpf(1) / 3, n)[n]
def in_pieces():
    """An integral from 1/4 to 3/4 of something that changes its form in between, by both of its forms."""
    q, g, h = f'{R.randint(9, 17)}/24', polynomial(2), function('x')
    f, left, right = pick([(f'Abs(x-{q})*({g})', f'({q}-x)*({g})', f'(x-{q})*({g})'), (f'If(x<{q},{g},{h})', g, h), (f'Max(x,{q})*({g})', f'({q})*({g})', f'x*({g})'), (f'Min(x^2,({q})^2)', 'x^2', f'({q})^2'), (f'Boole(x>{q})*({h})', '0*x', h),
                           (f'Piecewise({{{{{g},x<={q}}}}},{h})', g, h), (f'Floor(x+1-{q})*({g})', '0*x', g), (f'Sign({q}-x)*({h})', h, f'-({h})'), (f'Sqrt(({q}-x)^2)', f'{q}-x', f'x-{q}'), (f'Mod(x,{q})', 'x', f'x-{q}')])
    at = mp.mpf(q.split('/')[0]) / 24
    return f'Integrate({f},{{x,1/4,3/4}})', mp.quad(as_function(left), [mp.mpf(1) / 4, at]) + mp.quad(as_function(right), [at, mp.mpf(3) / 4])
def without_end():
    """An infinite sum of a quotient of polynomials."""
    a, c, n, p, q = R.randint(0, 4), R.randint(1, 9), R.randint(2, 4), R.randint(1, 5), R.randint(2, 6)
    f = pick([f'1/(x^2+{c})', f'1/(x^2+x+{c})', f'1/(x^2+3*x+{c + 2})', f'1/(x^2+{c})^2', f'1/({q}*x+{p})^{n}', f'1/((x+1)*({q}*x+{p}))', f'1/((x+1)*(x+2)*({q}*x+{p}))', f'1/((2*x+{2 * p - 1})*(2*x+{2 * q + 1}))', f'(x+{c})/((x+1)^2*(x+{p})^2)', f'1/(4*(x+1)^2-1)^{pick([1, 2])}'])
    return f'Sum({f.replace("x", "k")},{{k,{a},Infinity}})', mp.nsum(as_function(f), [a, mp.inf])
def over_all():
    """An integral from 0 to infinity."""
    b, c, d, s, n = R.randint(1, 5), R.randint(1, 4), R.randint(1, 6), R.randint(1, 5), R.randint(2, 4)
    waves = {f'Cos({c}*x)/({d}+x^2)', f'x*Sin({c}*x)/({d}+x^2)', f'Sin({c}*x)/(x*({d}+x^2))'}
    f = pick([f'x^({s}/2)*E^(-{b}*x)', f'x^{s}*E^(-{b}*x^2)', f'E^(-{b}*x^{n + 1})', f'E^(-{b}*x^2-{c}/x^2)', f'x^{s}/(E^({b}*x)-1)', f'x^{s}/(E^({b}*x)+1)', f'x^{s}*Csch({b}*x)', f'E^(-{b}*x^2)*Cos({c}*x)', f'E^(-{b}*x)*Sin({c}*x)/x', f'x^{s}/({c}+{d}*x^{s + n})', f'1/({c}+{d}*x^{n + 1})', f'Log(x)/({c}+x^2)', *sorted(waves)])
    g = as_function(f)
    return f'Integrate({f},{{x,0,Infinity}})', mp.quadosc(g, [0, mp.inf], omega=c) if f in waves else mp.quad(g, [0, 1, 4, 20, mp.inf])
def values():
    """Lines: an input, and the real and the imaginary part of its value with 20 digits. What mpmath cannot work out is left out."""
    mp.mp.dps, lines = 40, {}
    for kind, many in [(slope, 300), (area, 500), (coefficient, 200), (in_pieces, 80), (without_end, 60), (over_all, 80)]:
        most = len(lines) + many
        while len(lines) < most:
            try: asked, z = kind()
            except (ZeroDivisionError, ValueError, OverflowError): continue
            if mp.isfinite(z) and abs(z) < 1e12: lines[asked] = f'{asked}\t{mp.nstr(mp.re(z), 20)}\t{mp.nstr(mp.im(z), 20)}\n'
    return ''.join(lines.values())

if __name__ == '__main__':
    table = pathlib.Path('symbloo/calculus/reference.txt')
    # An empty line behind each one: Symja keeps some of what it has worked out, and then `g(x)` can be something.
    write_table([y for x in inputs() for y in (x, '')], table, sys.argv[1])
    # Where Symja breaks a long line it leaves a blank.
    table.write_text(table.read_text(encoding='utf-8').replace(' ', '').replace('\n\n', '\n'), encoding='utf-8', newline='\n')
    pathlib.Path('symbloo/calculus/values.txt').write_text(values(), encoding='utf-8', newline='\n')
