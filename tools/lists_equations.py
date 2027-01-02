# Writes symbloo/lists/zeros.txt, from the top folder: random equations with one unknown, and behind each of them its real solutions between -10 and 10, which are found without any rule, by looking at 40,000 places.   python tools/lists_equations.py
import cmath, math, pathlib, random, re

R = random.Random(5)
LOW, HIGH, PLACES = -10, 10, 40000
NAMES = {'Sin': cmath.sin, 'Cos': cmath.cos, 'Tan': cmath.tan, 'Sqrt': cmath.sqrt, 'Log': cmath.log, 'Abs': abs, 'E': math.e}

def some(a=-4, b=4): return R.choice([i for i in range(a, b + 1) if i])
def plus(b=4): return R.randint(1, b)
def more(i=None): i = some() if i is None else i; return f'+{i}' if i >= 0 else str(i)
def among(*texts): return R.choice(texts)

KINDS = [
    lambda: f'{some()}*Sin(x){more()}*Cos(x)=={R.randint(-4, 4)}', lambda: f'Sin(x)^2{more()}*Sin(x)=={R.randint(-3, 3)}', lambda: f'Sin(2*x)=={some()}*Cos(x)', lambda: f'Tan(x)=={some()}', lambda: f'Tan(x)^2=={plus()}',
    lambda: f'Sin(x)*Cos(x)=={among("1/2", "1/4", "0", "1/3", "-1/4", "1")}', lambda: f'Cos(2*x){more()}*Cos(x)=={R.randint(-3, 3)}', lambda: f'Sin(3*x)==Sin({among("x", "2*x")})', lambda: f'Sin(x)+Cos({plus(2)}*x)=={among("1/2", "0", "1")}',
    lambda: f'Cos({plus(3)}*x{more()})=={among("1/2", "0", "-1", "1", "1/3", "-1/2")}', lambda: f'(x{more()})*Cos(x)==0', lambda: f'1/Sin(x)=={some()}', lambda: f'Sin(x)+Sin({among(2, 3)}*x)==0', lambda: f'Tan(x)+1/Tan(x)=={some()}',
    lambda: f'Sin(x)==Cos({plus(3)}*x)', lambda: f'Cos(x)^2-Sin(x)^2=={among("1/2", "0", "1", "-1", "1/3")}', lambda: f'{plus()}*Cos(x)==Sin(x+1/{plus(3)})',
    lambda: f'E^(2*x){more()}*E^x=={R.randint(-4, 6)}', lambda: f'2^x+4^x=={plus(20)}', lambda: f'{plus(4) + 1}^(x{more()})=={plus(4) + 1}^({plus(3)}*x{more()})', lambda: f'E^x-E^(-x)=={some()}', lambda: f'E^x+E^(-x)=={plus(5)}',
    lambda: f'x*E^x=={among("1", "-1/4", "2", "-1/2", "5")}', lambda: f'E^x=={some()}*x{more()}', lambda: f'E^(3*x)-{plus()}*E^x+{plus(3)}*E^(-x)==0', lambda: f'E^(x^2)=={plus(9)}', lambda: f'2^(x^2-x)=={plus(8)}',
    lambda: f'Log(x)+Log(x{more()})=={R.randint(-1, 3)}', lambda: f'Log(x)^2{more()}*Log(x)=={R.randint(-2, 3)}', lambda: f'Log(x^2{more()})=={R.randint(-1, 3)}', lambda: f'2*Log(x)-Log(x{more()})=={R.randint(-1, 2)}', lambda: f'Log(Log(x))=={among(0, -1)}',
    lambda: f'x*Log(x)=={among("-1/4", "2", "5")}', lambda: f'Log(x)==x{more(-plus())}', lambda: f'Log(x{more()})=={some()}-Log({plus(3)}*x)',
    lambda: f'Sqrt(x{more()})=={some()}*x{more()}', lambda: f'Sqrt(x{more()})-Sqrt(x{more()})=={some()}', lambda: f'Sqrt(x{more()})+Sqrt({plus(3)}*x{more()})=={plus(6)}', lambda: f'(x{more()})^(1/3)=={some()}', lambda: f'Sqrt(x+Sqrt(x{more()}))=={plus()}',
    lambda: f'Sqrt(x^2{more()})==x{more()}', lambda: f'x+1/Sqrt(x{more()})=={some()}', lambda: f'x^(2/3){more()}*x^(1/3)=={some()}', lambda: f'Sqrt(1-x^2)=={some()}*x', lambda: f'x*Sqrt(x{more()})=={some()}',
    lambda: f'1/(x{more()})+1/(x{more()})=={R.randint(-3, 3)}', lambda: f'(x^2{more()})/(x{more()})=={R.randint(-5, 5)}', lambda: f'x/(x^2{more()})=={some()}/{plus()}', lambda: f'Abs(x{more()})=={plus(5)}', lambda: f'Abs(x^2{more()})=={plus(5)}',
    lambda: f'x^4{more()}*x^2{more()}==0', lambda: f'x^3{more()}*x{more()}==0', lambda: f'(x{more()})^4=={plus(16)}', lambda: f'x^6{more()}*x^3{more()}==0', lambda: f'x^4{more()}*x{more()}==0']

def value_of(text):
    """The difference of the sides at a place, or None where it is not real."""
    left, right = text.split('==')
    code = compile(re.sub(r'(?<![\w.])(\d+)(?![\w.])', r'\1.0', f'({left})-({right})'.replace('^', '**')), text, 'eval')
    def f(x):
        try: y = complex(eval(code, {'__builtins__': {}}, dict(NAMES, x=complex(x))))
        except (ZeroDivisionError, ValueError, OverflowError): return None
        return y.real if math.isfinite(y.real) and abs(y.imag) <= 1e-9 * max(1, abs(y.real)) else None
    return f

def halved(a, b, left_of):
    """The place between `a` and `b` up to which `left_of` holds."""
    for _ in range(100):
        m = (a + b) / 2
        if left_of(m): a = m
        else: b = m
    return a

def zeros(f):
    step = (HIGH - LOW) / PLACES
    xs = [LOW + step * (i + 0.123) for i in range(PLACES)]
    ys, found = [f(x) for x in xs], []
    def add(x):
        if not any(abs(x - z) < 1e-6 for z in found): found.append(x)
    for i in range(1, PLACES):
        (a, b), (y, z) = xs[i - 1:i + 1], ys[i - 1:i + 1]
        if (y is None) != (z is None):
            # It begins or ends to be real here, perhaps with a zero, or has one right beside that place.
            edge = halved(a, b, lambda x: (f(x) is None) == (y is None))
            inner = edge if z is None else b
            if z is not None: edge = halved(b, a, lambda x: f(x) is not None); inner = b
            at, other = f(edge), y if z is None else z
            if at is not None and abs(at) < 1e-6: add(edge)
            elif at is not None and at * other < 0: add(halved(edge, a if z is None else b, lambda x: (f(x) or 0) * at > 0))
            continue
        if y is None: continue
        if y == 0: add(a)
        elif y * z < 0:
            x = halved(a, b, lambda x: (f(x) or 0) * y > 0)
            # Beside a pole the values are large.
            if f(x) is not None and abs(f(x)) < 1e-5: add(x)
        elif i > 1 and ys[i - 2] is not None and abs(y) < abs(ys[i - 2]) and abs(y) <= abs(z) and abs(y) < 1e-2:
            # It comes near to 0 and goes away again.
            low, high = xs[i - 2], b
            for _ in range(200):
                m, n = low + (high - low) / 3, high - (high - low) / 3
                if abs(f(m) or 0) < abs(f(n) or 0): high = n
                else: low = m
            if abs(f(low) or 0) < 1e-11: add(low)
    return sorted(x for x in found if LOW < x < HIGH)

lines = {}
while len(lines) < 330:
    for kind in KINDS:
        text = kind()
        if text in lines: continue
        found = zeros(value_of(text))
        # One that holds everywhere is no equation.
        if len(found) < 40: lines[text] = found
# Near a double zero the values are too small for doubles to say where exactly it is, so neighbours count as one.
def joined(found): return [x for i, x in enumerate(found) if i == 0 or x - found[i - 1] > 1e-3]
pathlib.Path('symbloo/lists/zeros.txt').write_text(''.join(f'{t}\t{{{",".join(f"{round(x, 5) + 0.0:.5f}" for x in joined(z))}}}\n' for t, z in lines.items()), encoding='utf-8', newline='\n')
print(len(lines), 'equations')
