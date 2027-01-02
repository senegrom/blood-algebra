# Writes symbloo/forms/reference.txt, from the top folder: the inputs in tools/forms_inputs.txt and random ones, and behind each of them what Symja 3.2.0 makes of it. What it needs too long for is left out.
# It needs Java 21 or newer, and a folder with the jars of org.matheclipse:matheclipse-core:3.2.0 and of all that it rests on:   python tools/forms_table.py FOLDER
import pathlib, queue, random, subprocess, sys, threading

R = random.Random(20261230)
pick, chance = R.choice, lambda p: R.random() < p

def number(most=6):
    n = R.randint(1, most)
    return -n if chance(.35) else n
def signed(parts):
    """The parts as a sum, with a minus between them where one begins with it."""
    return '+'.join(parts).replace('+-', '-')
def monomial(letters, most=3):
    c, powers = number(), [(x, R.randint(0, most)) for x in letters]
    factors = [x if e == 1 else f'{x}^{e}' for x, e in powers if e]
    return '*'.join(([str(c)] if abs(c) != 1 or not factors else ['-1'] if c < 0 else []) + factors).replace('-1*', '-')
def polynomial(letters, terms=3, most=2):
    """A sum of at least two terms with different powers."""
    seen = {}
    while len(seen) < max(2, R.randint(2, terms)):
        m = monomial(letters, most)
        seen.setdefault(''.join(c for c in m if c.isalpha() or c == '^' or c.isdigit() and m[m.index(c) - 1:m.index(c)] == '^'), m)
    return signed(seen.values())
def linear(x):
    return pick([f'{x}{number():+d}', f'{x}{number():+d}', f'{R.randint(2, 4)}*{x}{number():+d}', f'{R.randint(1, 5)}-{x}'])
def some_letters(): return pick([['x'], ['x'], ['x'], ['x', 'y'], ['a', 'b'], ['a', 'b', 'x']])
def factor(ls): return linear(ls[0]) if len(ls) == 1 and chance(.7) else polynomial(ls, 2 if chance(.7) else 3, 1 if len(ls) > 1 else 2)
def product(ls, most=3):
    return '*'.join(f'({factor(ls)})' + pick(['', '', '', '^2', '^3']) for _ in range(R.randint(1, most)))
def fraction(ls):
    top = pick([lambda: str(number()), lambda: str(number()), lambda: ls[0], lambda: f'({polynomial(ls, 3, 2)})', lambda: f'({factor(ls)})'])()
    return f'{top}/({product(ls, 2)})' if chance(.8) else f'{top}/{pick(ls)}{pick(["", "^2"])}'
def sum_of_fractions(ls, many=3):
    parts = [fraction(ls) for _ in range(R.randint(2, many))]
    if chance(.2): parts.append(pick([ls[0], '1', '2', ls[-1]]))
    return signed(parts)

def expand():
    ls = some_letters()
    p = pick([lambda: product(ls), lambda: f'{pick(ls)}*{product(ls, 2)}', lambda: f'{product(ls, 2)}{pick("+-")}{product(ls, 2)}', lambda: f'({pick(["Sqrt(x)", "Sqrt(2)", "E^x", "Sin(x)", "I", "x^(1/3)", "1/x", "0.5", "2^x", "Pi"])}+{pick(["1", "x", "y", "Sqrt(3)", "2"])})^{R.randint(2, 4)}', lambda: f'({factor(ls)})/({factor(ls)})'])()
    return f'{pick(["Expand", "Expand", "Expand", "ExpandAll"])}({p})'
def expand_all():
    ls = some_letters()
    return pick([lambda: f'ExpandAll(1/({product(ls, 2)}))', lambda: f'ExpandAll(({factor(ls)})/({product(ls, 2)}))', lambda: f'ExpandAll({pick(["Sin", "f", "Log"])}({product(ls, 2)}))', lambda: f'ExpandNumerator({product(ls, 2)}/({product(ls, 2)}))', lambda: f'ExpandDenominator({factor(ls)}/({product(ls, 2)}))'])()
def together(): return f'Together({sum_of_fractions(some_letters())})'
def cancel():
    ls = some_letters()
    g = f'({factor(ls)})'
    return f'Cancel({g}*({factor(ls)})/({g}*({factor(ls)})))' if chance(.3) else f'Cancel(Expand({g}*({factor(ls)}))/Expand({g}*({factor(ls)})))'
def sides(): return f'{pick(["Numerator", "Denominator"])}({pick([lambda: fraction(some_letters()), lambda: "x^(a-b)*y^(-2)", lambda: pick(["2/3", "I/2", "E^(-x)", "x^(-n)", "a/b/c", "Sqrt(2)/3", "x/Sqrt(y)", "2^(1-x)", "-x/y"])])()})'
def factored():
    ls = some_letters()
    head = pick(['Factor'] * 6 + ['FactorSquareFree', 'FactorSquareFree', 'FactorList', 'FactorSquareFreeList'])
    return pick([lambda: f'{head}(Expand({product(ls)}))', lambda: f'{head}(Expand({product(ls)}))', lambda: f'{head}({polynomial(ls, 4, 3)})', lambda: f'Factor({sum_of_fractions(ls, 2)})', lambda: f'FactorTerms({polynomial(ls, 3, 2)})', lambda: f'Factor({pick("xyab")}^{R.randint(2, 9)}{pick(["-1", "+1", "-a^2", "-4", "-y^3"])})'])()
def apart():
    ls = pick([['x'], ['x'], ['x'], ['x', 'a']])
    down = '*'.join(f'({f})' + pick(['', '', '^2']) for f in dict.fromkeys(pick([f'x{number():+d}', 'x', 'x^2+1', f'x{pick(["+a", "-a", "+1"])}' if len(ls) > 1 else f'2*x{number():+d}', 'x^2+x+1']) for _ in range(R.randint(1, 3))))
    return f'Apart({pick(["1", "x", "x^2", "(x+1)", "(2*x-3)", "x^3", "(x^4+1)"])}/({down}),x)'
def by_powers():
    f = lambda: pick(['a', 'b', 'c', '2', '-3', 'a*b', 'y', '(a+b)', 'y^2'])
    p = signed([f'{f()}*x' + pick(['', '^2', '^2', '^3', '']) for _ in range(R.randint(2, 5))] + [f()])
    q = pick([p, p, f'(x+{f()})^{R.randint(2, 3)}', f'(x+a)*(x+{f()})', f'({p})*(x+1)'])
    return pick([lambda: f'Collect({q},x)', lambda: f'Collect({q},x)', lambda: f'Collect({q},{{x,y}})', lambda: f'Coefficient({q},x,{R.randint(0, 3)})', lambda: f'Coefficient({q},x)', lambda: f'CoefficientList({q},x)', lambda: f'CoefficientList({q},{{x,y}})', lambda: f'Exponent({q},{pick("xy")})', lambda: f'Exponent({q},x,List)', lambda: f'Variables({q})', lambda: f'PolynomialQ({q}+{pick(["1/x", "Sin(x)", "Sqrt(y)", "2^a", "x"])},x)'])()
def division():
    ls = pick([['x'], ['x'], ['x', 'a']])
    p, q = polynomial(ls, 4, 3), polynomial(ls, 3, 2)
    g = factor(ls)
    return pick([lambda: f'PolynomialGCD(Expand(({g})*({p})),Expand(({g})*({q})))', lambda: f'PolynomialGCD({p},{q})', lambda: f'PolynomialLCM({g},Expand(({g})*({q})))', lambda: f'PolynomialQuotient({p},{linear("x")},x)', lambda: f'PolynomialRemainder({p},{linear("x")},x)', lambda: f'PolynomialQuotientRemainder({polynomial(["x"], 4, 4)},{polynomial(["x"], 3, 2)},x)', lambda: f'Resultant({p},{q},x)', lambda: f'Resultant({p},{q},x)', lambda: f'Discriminant({q},x)'])()
def powers():
    f = lambda: pick(['a', 'b', 'x', 'y', '2', '3', 'a^2', 'b^n', 'x^(1/3)', '1/y', '-1', '6'])
    p = '*'.join(f() for _ in range(R.randint(1, 3)))
    return f'PowerExpand({pick([f"({p})^(1/2)", f"({p})^c", f"Log({p})", f"Log(({p})^n)", f"(({p})^m)^n"])})'
def simplify():
    ls = some_letters()
    trig = lambda: signed([f'{pick(["", "2*", "3*", "-", "a*"])}{pick(["Sin(x)", "Cos(x)", "Sin(x)^2", "Cos(x)^2", "Sin(x)*Cos(x)", "Sin(x)^2*Cos(x)^2", "1", "Cos(x)^4", "Sin(x)^4", "Tan(x)", "1/Cos(x)"])}' for _ in range(R.randint(2, 4))])
    roots = lambda: signed([f'{pick(["", "2*", "3*", "-", "x*"])}{pick(["Sqrt(2)", "Sqrt(3)", "Sqrt(6)", "1", "Sqrt(8)", "1/Sqrt(2)", "1/(1+Sqrt(2))", "Sqrt(x)", "I"])}' for _ in range(R.randint(2, 4))])
    return pick(['Simplify', 'Simplify', 'Simplify', 'FullSimplify']) + '(' + pick([lambda: sum_of_fractions(ls), lambda: sum_of_fractions(ls), lambda: fraction(ls), lambda: polynomial(ls, 4, 2), lambda: product(ls, 2), lambda: f'({sum_of_fractions(ls, 2)})/({sum_of_fractions(ls, 2)})', trig, trig, roots, lambda: f'({roots()})*({roots()})'])() + ')'
def over_parts(): return f'{pick(["Expand", "Factor", "Together", "Simplify", "Cancel"])}({pick([lambda: "{" + product(["x"], 2) + "," + fraction(["x"]) + "}", lambda: product(["x"], 2) + "==" + fraction(["y"]), lambda: product(["x"], 1) + "<" + product(["y"], 1), lambda: fraction(["x"]) + ">=0&&" + product(["y"], 1) + "!=0"])()})'

KINDS = [(expand, 260), (expand_all, 100), (together, 320), (cancel, 160), (sides, 60), (factored, 380), (apart, 200), (by_powers, 320), (division, 320), (powers, 80), (simplify, 420), (over_parts, 60)]

def inputs():
    lines = pathlib.Path('tools/forms_inputs.txt').read_text(encoding='utf-8').rstrip('\n').split('\n')
    for kind, many in KINDS:
        seen = set()
        while len(seen) < many: seen.add(kind())
        lines += sorted(seen)
    return list(dict.fromkeys(lines))

class Symja:
    """A running AskSymja, which answers one line after the other."""
    def __init__(self, folder):
        self.process = subprocess.Popen(['java', '-Xmx1200m', '-cp', folder + '/*', 'tools/AskSymja.java'], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, encoding='utf-8', errors='replace')
        self.said = queue.Queue()
        threading.Thread(target=lambda: [self.said.put(line) for line in self.process.stdout], daemon=True).start()
        # It needs some time to start.
        self.ask('1', 60)
    def ask(self, x, seconds=3):
        """The answer as text, which is "!" if Symja fails. If it takes longer than this, that is the end of it."""
        self.process.stdin.write(f'work\t{x}\n')
        self.process.stdin.flush()
        try: return self.said.get(timeout=seconds).split('\t')[0]
        except queue.Empty: self.process.kill(); raise TimeoutError

if __name__ == '__main__':
    asked, rows, symja = inputs(), [], Symja(sys.argv[1])
    for x in asked:
        try: answer = symja.ask(x)
        except TimeoutError: symja = Symja(sys.argv[1]); continue
        if answer != '!': rows.append(f'{x}\t{answer}\n')
    symja.process.kill()
    pathlib.Path('symbloo/forms/reference.txt').write_text(''.join(rows), encoding='utf-8', newline='\n')
    print(len(rows), 'of', len(asked), 'lines,', sum(map(len, rows)) // 1024, 'KB')
