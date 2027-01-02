# Writes symbloo/lists/reference.txt, from the top folder: the inputs in tools/lists_inputs.txt and random ones, and behind each of them what Symja 3.2.0 makes of it. An empty line begins anew, without the definitions of the lines before it.
# It needs Java and a folder with the jars of Symja, see eval_table.py:   python tools/lists_table.py FOLDER
import pathlib, random, sys
from eval_table import write_table

R = random.Random(20261230)
pick, chance = R.choice, lambda p: R.random() < p

def atom(): return pick(['1', '2', '3', '4', '5', '-1', '0', 'a', 'b', 'c', 'x', '1/2', '2', '3', 'Pi', 'Sqrt(2)'])
def listed(xs): return '{' + ','.join(map(str, xs)) + '}'
def flat(low=0, high=7, of=atom): return listed(of() for _ in range(R.randint(low, high)))
def nested(depth=2):
    if depth == 0 or chance(.3): return atom()
    return listed(nested(depth - 1) for _ in range(R.randint(0, 4))) if chance(.75) else f'{pick("fg")}({",".join(nested(depth - 1) for _ in range(R.randint(1, 3)))})'
def outer(depth=3): return listed(nested(depth - 1) for _ in range(R.randint(1, 4)))
def array(m, n, of=None): return listed(listed((of or atom)() for _ in range(n)) for _ in range(m))
def small(a=-6, b=6): return R.randint(a, b)
def level(): return pick(['1', '2', '3', '{1}', '{2}', '{1,2}', '{0,1}', '{-1}', '{-2}', '-1', '2', 'Infinity', '{0,Infinity}', '{2,-1}', '{-2,-1}', '{0}'])
def way(): return pick([lambda: str(small(-4, 5)), lambda: f'{{{R.randint(1, 3)},{small(-2, 3)}}}', lambda: f'{{{{{R.randint(1, 3)}}},{{{small(-3, 4)}}}}}', lambda: f'{{{{1}},{{2,{R.randint(1, 2)}}}}}'])()
def pattern(): return pick(['_Integer', '_', 'a', '2', 'x', '_Symbol', '{__}', '{_,_}', 'f(_)', '_?NumberQ', '1|2', '_List', '{___,2,___}', 'Except(1)', '_^_', '_Rational', '{a_,a_}'])
def function(): return pick(['f', 'f', 'g', '(#^2&)', '(#+1&)', '({#}&)', 'Length', 'Head'])
def of_two(): return pick(['f', 'Plus', 'Times', 'List', '(#1-#2&)', 'Power', '({#2,#1}&)', '(x*#1+#2&)'])

def taking():
    n = lambda: pick([str(small(-5, 5)), f'{{{small(-4, 5)}}}', f'{{{R.randint(1, 3)},{small(-3, 5)}}}', f'{{{small(-4, 4)},{small(-4, 4)}}}', f'{{{R.randint(1, 2)},{pick([-1, 5, 6])},{R.randint(1, 3)}}}', 'All'])
    return pick([lambda: f'{pick(["Take", "Drop"])}({flat(3, 8)},{n()})', lambda: f'{pick(["Rest", "Most", "Reverse"])}({pick([flat(0, 5), outer(2), "f(a,b,c)"])})', lambda: f'{pick(["RotateLeft", "RotateRight"])}({flat(1, 7)}{pick(["", "," + str(small(-9, 9))])})', lambda: f'{pick(["Take", "Drop"])}({array(4, 4)},{R.randint(1, 3)},{pick([-2, -1, 1, 2, "{2}", "{1,2}"])})'])()
def changing():
    x = pick([flat(3, 6), outer()])
    return pick([lambda: f'Insert({x},{atom()},{way()})', lambda: f'Delete({x},{way()})', lambda: f'MapAt({function()},{x},{way()})', lambda: f'Flatten({outer(4)}{pick(["", ",1", ",2", ",Infinity", ",1,List"])})', lambda: f'Partition({flat(2, 9)},{R.randint(1, 4)}{pick(["", ",1", ",2", ",3"])})',
                 lambda: f'Partition({flat(3, 7)},{R.randint(2, 4)},{R.randint(1, 2)},{{{pick([1, -1, 2, 1])},{pick([1, -1, -1, 2])}}},{pick(["z", "0", "{u,v}"])})', lambda: f'Partition({array(4, R.randint(2, 5))},{{{R.randint(1, 2)},{R.randint(1, 2)}}})'])()
def finding():
    x = outer()
    return pick([lambda: f'Position({x},{pattern()}{pick(["", "", "," + level(), "," + level() + "," + str(R.randint(1, 3))])})', lambda: f'Count({x},{pattern()}{pick(["", "," + level()])})', lambda: f'MemberQ({x},{pattern()}{pick(["", "," + level()])})', lambda: f'DeleteCases({x},{pattern()}{pick(["", "", "," + level()])})',
                 lambda: f'Level({x},{level()}{pick(["", "", ",f"])})', lambda: f'Select({flat(2, 8)},{pick(["IntegerQ", "EvenQ", "NumberQ", "(#>1&)", "Positive", "(#==a&)"])}{pick(["", "", ",1", ",2"])})', lambda: f'{pick(["Depth", "LeafCount", "Dimensions", "Length"])}({pick([x, x, array(R.randint(1, 3), R.randint(1, 3)), "a+b*c", "1/2", "f(x)^2"])})',
                 lambda: f'{pick(["VectorQ", "MatrixQ", "ListQ"])}({pick([flat(), array(2, 3), x, "a"])})', lambda: f'{pick(["VectorQ", "MatrixQ"])}({pick([flat(), array(2, 2)])},{pick(["NumberQ", "IntegerQ"])})'])()
def sets():
    n = lambda: flat(0, 7, lambda: pick(['1', '2', '3', 'a', 'b', '4', '-1', 'c']))
    return pick([lambda: f'{pick(["Union", "Intersection", "Complement"])}({",".join(n() for _ in range(R.randint(2, 3)))})', lambda: f'{pick(["Union", "Tally", "DeleteDuplicates", "OrderedQ"])}({n()})', lambda: f'DeleteDuplicates({flat(3, 8, small)},(Abs(#1-#2)<2&))',
                 lambda: f'SortBy({array(R.randint(2, 5), 2, lambda: small(-3, 3))},{pick(["First", "Last", "(#[[1]]+#[[2]]&)", "{Last,First}", "Total"])})', lambda: f'Order({atom()},{atom()})', lambda: f'OrderedQ({flat(2, 3, small)}{pick(["", ",Greater", ",LessEqual"])})', lambda: f'Sort({flat(3, 7, lambda: pick([atom(), "a+b", "x^2", "2*x", "f(x)"]))})'])()
def applying():
    n = R.randint(1, 3)
    return pick([lambda: f'Thread(f({",".join(pick([atom(), listed(atom() for _ in range(n))]) for _ in range(R.randint(1, 3)))}))', lambda: f'MapThread({of_two()},{array(2, n)})', lambda: f'MapIndexed(f,{pick([flat(1, 4), outer(2)])}{pick(["", "", ",2", ",{2}"])})', lambda: f'{pick(["Fold", "FoldList"])}({of_two()},{atom()},{flat(0, 4)})',
                 lambda: f'{pick(["Fold", "FoldList"])}({of_two()},{flat(1, 4)})', lambda: f'{pick(["Nest", "NestList"])}({pick(["f", "(#^2&)", "(1/(1+#)&)", "(2*#+1&)"])},{pick(["x", "2", "a"])},{R.randint(0, 4)})', lambda: f'Array({pick(["f", "(#^2&)", "(10+#&)"])},{R.randint(0, 5)}{pick(["", ",0", ",-1", ",a"])})', lambda: f'Array({of_two()},{{{R.randint(1, 3)},{R.randint(1, 3)}}}{pick(["", ",0", ",{0,2}"])})',
                 lambda: f'Outer({of_two()},{flat(1, 3)},{pick([flat(1, 3), array(2, 2)])})', lambda: f'Inner({of_two()},{listed(atom() for _ in range(n))},{listed(atom() for _ in range(n))},{pick(["Plus", "g", "List"])})', lambda: f'Through({pick(["(f+g)", "f(g,h)", "{f,g}"])}[{pick(["x", "x,y"])}])', lambda: f'MapAll(f,{outer(2)})', lambda: f'ConstantArray({atom()},{pick(["3", "{2,2}", "0", "{1,3}"])})'])()
COUNT = iter(range(1, 10 ** 6))
def loops():
    s, i, c, x = (f'{n}{next(COUNT)}' for n in ('s', 'i', 'c', 'x'))
    test = lambda: pick([f'EvenQ({i})', f'{i}>{R.randint(2, 6)}', f'{s}>{R.randint(5, 30)}', f'{i}=={R.randint(1, 5)}'])
    do = lambda: pick([f'{s}+={i}', f'{s}={s}*2+{i}', f'{s}={s}+{i}^2', f'If({test()},{s}+=1,{s}+=2)', f'If({test()},Break());{s}+={i}', f'If({test()},Continue());{s}+={i}', f'{s}-={i}'])
    n = R.randint(2, 7)
    loop = pick([f'Do({do()},{{{i},{n}}})', f'Do({do()},{{{i},{R.randint(-2, 2)},{n},{R.randint(1, 3)}}})', f'For({i}=1,{i}<={n},{i}++,{do()})', f'{i}=0;While({i}<{n},{i}++;{do()})', f'Do(Do({do()},{{{c},{R.randint(1, 3)}}}),{{{i},{n}}})'])
    return pick([[f'{s}={R.randint(0, 3)};', loop + f';{s}'], [f'f{next(COUNT)}({x}_):=Module({{{s}={x}}},{loop};{s})', None], [f'NestWhile((#*{R.randint(2, 3)}+{R.randint(0, 2)}&),{R.randint(1, 3)},#<{R.randint(5, 90)}&)'], [f'NestWhileList((If(EvenQ(#),#/2,3*#+1)&),{R.randint(2, 20)},#>1&)'], [f'FixedPoint((If(#>{R.randint(1, 9)},#-{R.randint(1, 3)},#)&),{R.randint(5, 30)})']])
def called(lines): return [lines[0], lines[0].split('(')[0] + f'({R.randint(0, 4)})'] if lines[-1] is None else lines

def number(): return str(R.randint(-6, 6)) if chance(.8) else f'{R.randint(-7, 7)}/{R.randint(2, 5)}'
def describing():
    n = lambda: flat(2, 7, number)
    return pick([lambda: f'{pick(["Total", "Mean", "Median", "Variance", "StandardDeviation", "Accumulate", "Differences"])}({n()})', lambda: f'{pick(["Total", "Mean", "Median", "Variance", "Accumulate"])}({array(3, 2, number)})', lambda: f'Total({array(2, 3)},{pick(["2", "{2}", "{1}", "Infinity", "{-1}"])})',
                 lambda: f'{pick(["Total", "Mean", "Accumulate", "Differences"])}({flat(1, 5)})', lambda: f'Norm({n()}{pick(["", "", ",1", ",Infinity", ",3"])})', lambda: f'Normalize({n()})', lambda: f'{pick(["Mean", "Median", "Total", "Variance"])}({flat(2, 6, lambda: f"{R.uniform(-9, 9):.1f}")})'])()

def letter_entry(): return pick(['a', 'b', 'x', 'y', '1', '2', '0', '-1', 'x+1', 'a*x', '3', '1/2'])
def root_entry(): return pick(['Sqrt(2)', '1', '0', 'Sqrt(3)', '1+Sqrt(2)', '-1', '2', 'I', '1-I'])
def decimal(): return pick([f'{R.uniform(-9, 9):.1f}', str(R.randint(-5, 5))])
def matrices():
    of = pick([number, number, number, letter_entry, letter_entry, root_entry, decimal])
    n = R.randint(2, 4 if of is number else 3)
    m = array(n, n, of)
    one = array(R.randint(1, 4), R.randint(1, 4), of)
    # Often one row is made of the others.
    wide = n + R.randint(0, 2)
    rows = [[R.randint(-4, 4) for _ in range(wide)] for _ in range(n)]
    if chance(.6): rows[-1] = [a * 2 - b for a, b in zip(rows[0], rows[-2], strict=True)]
    low = listed(map(listed, rows))
    return pick([lambda: f'Det({m})', lambda: f'Det({m})', lambda: f'Inverse({m})', lambda: f'Inverse({array(n, n, number)})', lambda: f'RowReduce({pick([one, low, m])})', lambda: f'MatrixRank({pick([one, low])})', lambda: f'NullSpace({low})', lambda: f'LinearSolve({m},{flat(n, n, of)})', lambda: f'LinearSolve({low},{flat(n, n, number)})',
                 lambda: f'{m}.{array(n, R.randint(1, 3), of)}', lambda: f'{m}.{flat(n, n, of)}', lambda: f'Transpose({one})', lambda: f'Tr({m})', lambda: f'MatrixPower({array(n, n, number)},{R.randint(-2, 5)})', lambda: f'CharacteristicPolynomial({pick([m, array(n, n, number)])},t)', lambda: f'Cross({flat(3, 3, of)},{flat(3, 3, of)})', lambda: f'Minors({array(3, 3, number)}{pick(["", ",1", ",2"])})',
                 lambda: f'{pick(["Eigenvalues", "Eigenvectors"])}({array(2, 2, number)})', lambda: f'Eigenvalues({triangular()})', lambda: f'IdentityMatrix({R.randint(1, 4)})', lambda: f'DiagonalMatrix({flat(1, 4, of)})'])()
def triangular(): n = R.randint(2, 4); return listed(listed(R.randint(-5, 5) if j >= i else 0 for j in range(n)) for i in range(n))

def equations():
    x, r = pick('xyzt'), lambda: R.randint(-5, 5)
    linear = lambda: pick([f'({x}{r():+d})', f'({R.randint(2, 5)}*{x}{r():+d})', x])
    quadratic = lambda: f'({pick(["", "2*", "3*"])}{x}^2{r():+d}*{x}{r():+d})'
    p = pick([lambda: quadratic(), lambda: linear() + '*' + linear(), lambda: quadratic() + '*' + linear(), lambda: f'{x}^{R.randint(2, 6)}{r():+d}', lambda: f'{linear()}*{linear()}*{linear()}', lambda: f'{x}^4{r():+d}*{x}^2{r():+d}'])()
    with_letters = lambda: pick([f'a*{x}+b=={r()}', f'a*{x}^2+b*{x}=={r()}', f'{x}^2-a^2==0', f'{x}^2+a*{x}+b==0', f'a/{x}+b=={r()}', f'{x}^3==a', f'(a*{x}+b)/({x}{r():+d})==c', f'{x}^2-(a+b)*{x}+a*b==0', f'({x}{r():+d})^3==a'])
    root = lambda: pick([f'Sqrt({x}{r():+d})=={R.randint(0, 5)}', f'Sqrt({x})+{x}=={R.randint(1, 20)}', f'Sqrt({x}{R.randint(0, 5):+d})=={x}{r():+d}', f'{x}^(1/3)=={R.randint(1, 4)}', f'{x}+Sqrt({x}+a)==b'])
    back = lambda: pick([f'{pick(["2", "3", "E", "10", "a"])}^{x}=={R.randint(1, 9)}', f'Log({x}{pick(["", "+1", "-2"])})=={R.randint(-1, 3)}', f'E^(2*{x})-{R.randint(2, 5)}*E^{x}+{R.randint(1, 4)}==0', f'{pick(["Sin", "Cos", "Tan"])}({x})=={pick(["0", "1", "1/2", "a", "-1"])}', f'2^(3*{x}{r():+d})=={R.randint(1, 9)}', f'Abs({x}{r():+d})=={R.randint(1, 5)}'])
    e = pick([lambda: p + '==0', lambda: p + '==0', lambda: p + f'=={r()}', with_letters, with_letters, root, back])()
    return pick([lambda: f'Solve({e},{x})', lambda: f'Solve({e},{x})', lambda: f'Solve({p}==0,{x})', lambda: f'NSolve({p}==0,{x})', lambda: f'{pick(["Roots", "NRoots"])}({p}==0,{x})', systems, systems, lambda: f'Solve({p}==0&&{x}>0,{x})'])()
def systems():
    n = R.randint(2, 3)
    names, a = 'xyz'[:n], [[R.randint(-4, 4) for _ in range(n)] for _ in range(n)]
    if chance(.2): a[-1] = [2 * v for v in a[0]]
    side = lambda row: '+'.join(f'{v}*{l}' for v, l in zip(row, names, strict=True) if v).replace('+-', '-') or '0'
    if chance(.25): return f'Solve({{{pick(["x^2+y^2==25", "x*y==6", "x^2-y==1", "x^2+y^2==5"])},{pick(["x+y==5", "x-y==1", "y==x+1", "x==2*y", "x+y==7"])}}},{{x,y}})'
    if chance(.2): return 'Solve({a*x+b*y==' + pick('123cx'[:4]) + ',' + pick(['x-y==0', 'c*x+d*y==1', 'x+y==a', 'x-b*y==2']) + '},{x,y})'
    return f'{pick(["Solve", "Solve", "NSolve"])}({{{",".join(f"{side(row)}=={R.randint(-9, 9)}" for row in a)}}},{{{",".join(names)}}})'

KINDS = [(taking, 220), (changing, 260), (finding, 330), (sets, 220), (applying, 300), (describing, 260), (matrices, 620), (equations, 620)]

def inputs():
    lines = pathlib.Path('tools/lists_inputs.txt').read_text(encoding='utf-8').rstrip('\n').split('\n')
    known = set(lines)
    for kind, many in KINDS:
        seen = set()
        while len(seen) < many:
            x = kind()
            if x not in known: seen.add(x)
        lines += [''] + sorted(seen)
    for _ in range(90): lines += [''] + called(loops())
    return lines

if __name__ == '__main__': write_table(inputs(), 'symbloo/lists/reference.txt', sys.argv[1])
