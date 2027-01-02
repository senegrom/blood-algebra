# Writes symbloo/functions/reference.txt, from the top folder: the inputs in tools/functions_inputs.txt, all functions of angles at the arguments that matter, and random ones, and behind each of them what Symja 3.2.0 makes of it.
# It needs Java and a folder with the jars of Symja, see eval_table.py:   python tools/functions_table.py FOLDER
import pathlib, random, re, sys
from eval_table import write_table

R = random.Random(20261231)
pick, chance = R.choice, lambda p: R.random() < p
CIRCLE, HYPERBOLA = ['Sin', 'Cos', 'Tan', 'Cot', 'Sec', 'Csc'], ['Sinh', 'Cosh', 'Tanh', 'Coth', 'Sech', 'Csch']
ANGLES = CIRCLE + HYPERBOLA
ARCS = ['Arc' + f for f in ANGLES]

def systematic():
    args = '0 1 -1 2 -2 1/2 -1/2 I -I 2*I -2*I I/2 1+I 1-I -1+I -1-I -6-3*I x -x -2*x x/2 -x/2 x+y -x+y x-y -x-y 1-x -1+x I*x -I*x 2*I*x (1+I)*x I*x+y x+I I+I*x a*b -a*b I*a*b -x*(a-b) (-1+x)*y Pi -Pi Infinity -Infinity I*Infinity -I*Infinity ComplexInfinity Indeterminate 0.5 -0.5 2.5 0.0 0.5+0.3*I 2.5*I x^2 Sqrt(x) -Sqrt(2) Sqrt(2)-1 Sqrt(2)-2 1-Sqrt(2) Log(2)'.split()
    lines = [f'{f}({a})' for f in ANGLES + ARCS for a in args]
    for f in CIRCLE:
        lines += [f'{f}({n}*Pi/{d})' for d in (5, 7, 8, 10, 12) for n in range(-3, 2 * d + 2)]
        lines += [f'{f}({a})' for a in 'x+Pi x-Pi x-2*Pi x+Pi/2 x-Pi/2 x-3*Pi/2 x+Pi/3 x-Pi/3 x+2*Pi/3 x-2*Pi/3 x+3*Pi/4 x-Pi/5 x+7*Pi x+5*Pi/2 Pi-x Pi/2-x -x-Pi/2 2*Pi-x 3*Pi/2-x Pi/3-x Pi+1 Pi/2+1 1-Pi x+y+Pi 2*x+Pi/2 x*Pi x+y*Pi I*Pi I*Pi/3 x+I*Pi 1.5*Pi x+Pi/7 (1+I)*Pi (1/2+I)*Pi (x+Pi)/2 Pi*(1+x) 100*Pi/7 10^20*Pi (10^20+1/6)*Pi Pi/3-2*x+y Pi*Floor(x)+y'.split()]
    for f in HYPERBOLA:
        lines += [f'{f}({a})' for a in 'I*Pi I*Pi/2 -I*Pi/2 I*Pi/3 I*Pi/4 I*Pi/5 I*Pi/7 2*I*Pi/3 7*I*Pi/6 3*I*Pi x+I*Pi x-I*Pi x+2*I*Pi x+I*Pi/2 x-I*Pi/2 x+3*I*Pi/2 x+I*Pi/3 x+2*I*Pi/3 x-I*Pi/3 x+5*I*Pi/2 Log(x) Log(2) 2*Log(x) -Log(x) x+Pi (1+I)*Pi I*x+I*Pi I*Pi*x'.split()]
    for some, others in ((CIRCLE, ARCS[:6]), (HYPERBOLA, ARCS[6:])):
        lines += [f'{f}({a.replace("g", g)})' for f in some for g in others for a in ('g(x)', 'g(2)', 'g(1/3)', 'g(x+y)', '2*g(x)', 'g(x)/2', '3*g(x)')]
        lines += [f'{g}({f}({a}))' for f, g in zip(some, others) for a in ('x', '1', '2', '4', '10', '-1', 'Pi/3', 'Pi/7', '9*Pi/7', '20', 'I', '2*I')]
    return lines

def fraction(most=9): p, q = R.randint(1, most), pick([1, 1, 2, 3, 4, 5, 6, 8, 12]); return ('-' if chance(.4) else '') + (f'{p}/{q}' if q > 1 else str(p))
def letters(): return '+'.join(pick(['', '', '-', '2*', '-3*', 'I*', '1/2*']) + pick(['x', 'y', 'a', 'b', 'x', 'x*y', 'x^2']) for _ in range(R.randint(1, 2))).replace('+-', '-')
def constant(): return pick(['2', '3', '1/2', '5/3', 'Pi', 'E', 'Sqrt(2)', 'Sqrt(5)', '(1+Sqrt(2))', '(Pi-4)', '(-2)', 'I', '(1+I)', '(2-3*I)', 'Log(2)', 'Sin(1)', '(-1)^(1/3)', 'EulerGamma'])
def real_constant(): return pick([lambda: f'{pick(["Pi", "E", "Sqrt(2)", "Sqrt(7)", "Log(3)", "Sin(1)", "Pi^2", "E^2", "2^(1/3)", "ArcTan(2)"])}*{R.randint(1, 60)}/{R.randint(1, 9)}', lambda: f'{pick(["Pi", "E", "Sqrt(3)"])}{pick("+-")}{pick(["Pi", "E", "Sqrt(5)", "7/2"])}', lambda: f'-{R.randint(1, 20)}/{R.randint(2, 9)}', lambda: f'{R.uniform(-9, 9):.2f}'])()
def shifted(): return f'{pick(CIRCLE)}({letters()}+{fraction()}*Pi)' if chance(.7) else f'{pick(HYPERBOLA)}({letters()}+{fraction()}*I*Pi)'
def simple(): return pick([lambda: letters(), lambda: fraction(), lambda: constant(), lambda: f'{fraction()}*{constant()}', lambda: f'{letters()}+{fraction()}'])()
def nested(): return f'{pick(ANGLES + ARCS + ["Log", "Log", "Exp"])}({pick(ANGLES + ARCS + ["Log", "Abs", "Exp"])}({simple()}))'
def of_powers(): return f'Log({"*".join(pick(["x", "y", "2", "3", "E", "E^2", "Pi", "x^2", "Sqrt(2)", "E^x", "I", "(-1)", "1/2", "E^(I*Pi/3)", "x^(1/2)", "a^b", "E^(3*I)", "Sqrt(Pi)"]) for _ in range(R.randint(1, 3)))})'
def of_logs(): return pick(['*', '/', '+', '-']).join(pick(['', '', '2*', 'x*']) + f'Log({pick(["2", "4", "8", "3", "9", "27", "1/2", "2/3", "4/9", "10", "100", "1/8", "x", "6", "E*x", "x^2"])})' for _ in range(2))
def parts(): return f'{pick(["Abs", "Sign", "Re", "Im", "Conjugate", "Arg"])}({pick([lambda: "*".join(pick([constant(), pick("xyz"), pick("xy") + pick(["^2", "^3", "^(-1)", "^(1/2)", "^a"])]) for _ in range(R.randint(1, 3))), lambda: letters() + pick("+-") + constant(), lambda: constant() + pick("+-*/") + constant(), lambda: constant() + "^(" + fraction(4) + ")"])()})'
def rounding(): return f'{pick(["Floor", "Ceiling", "Round", "IntegerPart", "FractionalPart"])}({pick([real_constant, real_constant, real_constant, lambda: letters() + pick(["", "+2", "-1/2"])])()})'
def extremes(): return f'{pick(["Max", "Min"])}({",".join(pick([real_constant(), "x", "y", fraction()]) for _ in range(R.randint(2, 4)))})'
def squares():
    x, y = pick(['x', '2*x', 'a+b', '1']), pick(['x', 'x', 'x', 'y'])
    f = pick(ANGLES); g = pick([h for h in (CIRCLE if f in CIRCLE else HYPERBOLA) if h != f])
    c = lambda: pick(['', '', '2*', '3*', '-', 'a*'])
    return f'{pick(["", "a+", "1-", "x^2+"])}{c()}{f}({x})^2{pick("+-")}{c()}{g}({x if y == "x" else y})^2'.replace('+-', '-').replace('--', '+')
def quotients():
    some, x = pick([CIRCLE, CIRCLE, HYPERBOLA]), pick(['x', 'x', '2*x', 'a+b', '1'])
    return pick(['', '', '2*', 'x*', 'Sqrt(2)*']) + pick(['*', '/', '*']).join(f'{pick(some)}({x})' + pick(['', '', '^2', '^3', '^(-1)', '^(1/2)']) for _ in range(R.randint(2, 4)))
def decimal(): return f'{R.uniform(-3, 3):.{pick([1, 2, 5])}f}'
def of_decimals(): return pick([lambda: f'{pick(ANGLES + ARCS + ["Log", "Exp", "Abs", "Arg", "Sign"])}({decimal()})', lambda: f'{pick(ANGLES + ARCS + ["Log", "Abs", "Arg"])}({decimal()}{pick("+-")}{R.uniform(0, 3):.2f}*I)', lambda: f'ArcTan({decimal()},{decimal()})', lambda: f'N({nested()})', lambda: f'N({constant()}*{constant()}+{pick(["x", "Pi", "1/3"])})', lambda: f'{decimal()}*{pick(ANGLES)}({fraction()})+{pick(["x", "1", "Pi"])}'])()
def compared(): return f'{pick([real_constant(), pick(ANGLES) + "(" + fraction() + ")", "Log(" + str(R.randint(2, 9)) + ")", "ArcTan(" + str(R.randint(2, 9)) + ")"])}{pick(["<", ">", "==", "<=", "!="])}{real_constant()}'

def angle(): return pick(['x', 'y', 'x', '2*x', '3*x', 'x+y', 'x-y', 'a*x', '2*x-y', 'x+Pi/4', '-2*x', 'x/2'])
def other_forms():
    some = pick([CIRCLE, CIRCLE, HYPERBOLA])
    product = lambda: pick(['', '', '2*', 'a*']) + '*'.join(f'{pick(some[:2] if chance(.8) else some)}({angle()})' + pick(['', '', '^2', '^3']) for _ in range(R.randint(1, 3)))
    exponential = lambda: pick(['', '', '2*', 'a*', 'I/2*']) + pick(['E', 'E', 'E', '2', '(-1)']) + f'^({pick(["", "-", "2*", "I*", "-I*", "2*I*"])}{pick(["x", "y", "(x+y)"])}{pick(["", "", "+a", "-I*y"])})'
    point = lambda: pick(['(x+I*y)', '(x-I*y)', '(2*x+I)', '(1+I*x)', '(a+I*b)'])
    return pick([lambda: f'TrigExpand({product()})', lambda: f'TrigExpand({product()}{pick("+-")}{product()})', lambda: f'TrigReduce({product()})', lambda: f'TrigReduce({product()}{pick("+-")}{product()})', lambda: f'TrigToExp({product()}{pick(["", "+" + product()])})', lambda: f'ExpToTrig({exponential()}{pick(["", "", "+" + exponential(), "-" + exponential()])})',
                 lambda: f'ComplexExpand({pick(["Sin", "Cos", "Tan", "Sinh", "Cosh", "Tanh", "Exp", "Log", "Abs", "Conjugate", "Csc"])}({point()}){pick(["", "+x", "*y"])})', lambda: f'ComplexExpand({point()}^{pick("234")}*{point()})', lambda: f'ComplexExpand({pick(["Re", "Im", "Abs"])}({point()}{pick("*/")}{point()}))'])()

KINDS = [(other_forms, 400), (shifted, 350), (nested, 350), (of_powers, 200), (of_logs, 160), (parts, 420), (rounding, 250), (extremes, 80), (squares, 160), (quotients, 300), (of_decimals, 350), (compared, 160)]
def inputs():
    lines = pathlib.Path('tools/functions_inputs.txt').read_text(encoding='utf-8').rstrip('\n').split('\n') + systematic()
    seen = set(lines)
    for kind, many in KINDS:
        left = many
        while left:
            x = kind()
            if x not in seen: seen.add(x); lines.append(x); left -= 1
    return list(dict.fromkeys(lines))

if __name__ == '__main__':
    write_table(inputs(), 'symbloo/functions/reference.txt', sys.argv[1])
    # Where Symja breaks a long line it leaves a blank.
    table = pathlib.Path('symbloo/functions/reference.txt')
    table.write_text(re.sub(r' +(?=[^\t\n]*$)', '', table.read_text(encoding='utf-8'), flags=re.M), encoding='utf-8', newline='\n')
