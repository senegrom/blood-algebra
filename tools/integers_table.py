# Writes symbloo/integers/reference.txt, from the top folder: the inputs in tools/integers_inputs.txt, all functions of this part at the arguments that matter, and random ones, and behind each of them what Symja 3.2.0 makes of it.
# It needs Java and a folder with the jars of Symja, see eval_table.py:   python tools/integers_table.py FOLDER
import pathlib, random, sys
from eval_table import write_table

R = random.Random(20261230)
pick, chance = R.choice, lambda p: R.random() < p

def whole(most=60, least=None): return R.randint(-most if least is None else least, most)
def fraction(most=20): return f'{whole(most)}/{R.randint(2, 12)}'
def decimal(most=9): return f'{R.uniform(-most, most):.{pick([1, 2, 4])}f}'
def real(most=30): return pick([lambda: str(whole(most)), lambda: str(whole(most)), lambda: fraction(most), lambda: decimal(most)])()
def large(): return str(R.randint(1, 10 ** R.randint(2, 11)))

def systematic():
    lines = []
    for n in range(0, 13):
        lines += [f'{f}({n})' for f in 'Factorial Factorial2 Fibonacci LucasL BernoulliB EulerE CatalanNumber PartitionsP PartitionsQ Subfactorial BellB HarmonicNumber Prime EulerPhi MoebiusMu Divisors FactorInteger PrimitiveRootList NextPrime Zeta PolyGamma Gamma LogGamma'.split()]
        lines += [f'{f}({n},x)' for f in 'LegendreP ChebyshevT ChebyshevU HermiteH LaguerreL GegenbauerC Fibonacci LucasL BernoulliB EulerE BellB Cyclotomic'.split() if n]
        lines += [f'{f}({n},{x})' for f in 'LegendreP ChebyshevT ChebyshevU HermiteH LaguerreL Cyclotomic'.split() for x in ('1/3', '0.3', '-2', '1+I', 'Sqrt(2)') if n < 7]
        lines += [f'{f}({n},{m})' for f in ('StirlingS1', 'StirlingS2', 'Binomial', 'Pochhammer') for m in range(0, 8)]
        lines += [f'Gamma({2 * n - 7}/2)', f'Factorial({2 * n - 7}/2)', f'Factorial2({-n})', f'Zeta({-n})', f'Zeta({2 * n})', f'PolyGamma(0,{n})', f'Cyclotomic({n + 13},x)', f'LaguerreL({n % 5},{n % 3},x)', f'LegendreP({n % 5},{n % 3},x)', f'ContinuedFraction(Sqrt({n + 1}))', f'ContinuedFraction({n}/7)', f'HarmonicNumber({n},2)', f'HarmonicNumber(n,{-n})']
    args = '0 1 -1 2 3 1/2 -1/2 1/3 I -I 2*I x -x 2*x -x-y x-y y-x 1-x x+1 I*x -I*x a*b -a*b Pi -Pi Sqrt(2) Infinity -Infinity I*Infinity -I*Infinity ComplexInfinity 0.5 -0.5 2.5 0.0 1.5+0.5*I'.split()
    lines += [f'{f}({a})' for f in 'Gamma LogGamma Erf Erfc Erfi Zeta ExpIntegralEi LogIntegral SinIntegral CosIntegral SinhIntegral CoshIntegral FresnelC FresnelS ProductLog Factorial HarmonicNumber InverseErf KroneckerDelta DiracDelta DiscreteDelta'.split() for a in args]
    lines += [f'{f}({v},{z})' for f in ('BesselJ', 'BesselY', 'BesselI', 'BesselK') for v in ('0', '1', '2', '-1', '1/2', '-1/2', 'n') for z in ('0', 'x', '1.5', '0.3', 'Infinity')]
    return lines

def of_two(): return f'{pick(["GCD", "LCM", "Mod", "Mod", "Quotient", "Quotient", "QuotientRemainder", "Divisible", "CoprimeQ"])}({real()},{real()})'
def of_wholes(): return pick([lambda: f'{pick(["GCD", "LCM", "CoprimeQ", "Multinomial"])}({",".join(str(whole(20, 1)) for _ in range(R.randint(2, 4)))})', lambda: f'{pick(["GCD", "LCM"])}({fraction()},{fraction()},{whole()})', lambda: f'Mod({real()},{whole(9, 2)},{real(5)})', lambda: f'PowerMod({whole()},{whole(20)},{whole(90, 2)})', lambda: f'JacobiSymbol({whole()},{2 * whole(40, 1) + 1})', lambda: f'IntegerExponent({whole(5000)},{whole(6, 2)})', lambda: f'ExtendedGCD({whole(90, 1)},{whole(90, 1)})', lambda: f'ChineseRemainder({{{whole(9, 0)},{whole(9, 0)}}},{{{pick([5, 7, 9, 11])},{pick([4, 8, 13])}}})'])()
def of_primes(): return f'{pick(["FactorInteger", "FactorInteger", "Divisors", "EulerPhi", "MoebiusMu", "PrimeQ", "SquareFreeQ", "NextPrime"])}({large()})' if chance(.7) else pick([lambda: f'DivisorSigma({whole(3)},{whole(500, 1)})', lambda: f'FactorInteger({fraction(500)})', lambda: f'PrimePi({real(900)})', lambda: f'Prime({whole(5000, 1)})', lambda: f'PrimitiveRootList({whole(60, 2)})'])()
def of_digits(): return pick([lambda: f'IntegerDigits({large()},{whole(20, 2)})', lambda: f'IntegerLength({large()},{whole(20, 2)})', lambda: f'DigitCount({large()},{whole(12, 2)})', lambda: f'FromDigits({{{",".join(str(whole(9, 0)) for _ in range(R.randint(1, 6)))}}},{whole(12, 2)})', lambda: f'ContinuedFraction({fraction(400)})', lambda: f'ContinuedFraction({pick(["", "1+", "2-", "1/3+"])}Sqrt({whole(40, 2)}){pick(["", "/2", "/3"])},{whole(9, 1)})', lambda: f'ContinuedFraction({pick(["Pi", "E", "Pi^2", "Log(2)", "2^(1/3)", "Sin(1)"])},{whole(12, 1)})', lambda: f'FromContinuedFraction({{{",".join(str(whole(9, 1)) for _ in range(R.randint(1, 6)))}}})', lambda: f'FromContinuedFraction({{{whole(5, 0)},{{{",".join(str(whole(6, 1)) for _ in range(R.randint(1, 3)))}}}}})'])()
def counted():
    letter = lambda: pick(['n', 'n+1', 'n-2', '2*n', 'x/2'])
    return pick([lambda: f'Binomial({real(12)},{whole(8, 0)})', lambda: f'Binomial({fraction(12)},{fraction(12)})', lambda: f'Binomial({letter()},{pick([str(whole(5, 0)), "n", "n-1", "n-3"])})', lambda: f'Pochhammer({pick([real(9), letter()])},{whole(5)})', lambda: f'Multinomial({whole(6, 0)},{whole(6, 0)},{letter()})', lambda: f'Beta({pick([str(whole(9, 1)), fraction(9)])},{pick([str(whole(9, 1)), fraction(9)])})', lambda: f'Fibonacci({whole(200)})', lambda: f'LucasL({whole(100)})', lambda: f'HarmonicNumber({whole(30, 1)},{whole(4)})', lambda: f'BernoulliB({whole(8, 0)},{pick([real(5), "x+1", "2*x"])})', lambda: f'StirlingS2({whole(30, 0)},{whole(9, 0)})', lambda: f'PolyGamma({whole(4, 0)},{pick([str(whole(9, 1)), decimal(6)])})', lambda: f'Zeta({whole(6, 2)},{whole(3, 1)})'])()
def chosen():
    xs = lambda n: '{' + ','.join(pick(['a', 'b', 'c', '1', '2', 'x+y', 'a']) for _ in range(R.randint(0, n))) + '}'
    size = lambda: pick([str(whole(3, 0)), f'{{{whole(3, 0)}}}', f'{{{whole(2, 0)},{whole(3, 1)}}}', 'All'])
    return pick([lambda: f'Permutations({xs(4)})', lambda: f'Permutations({xs(4)},{size()})', lambda: f'Subsets({xs(4)})', lambda: f'Subsets({xs(5)},{size()})', lambda: f'Tuples({xs(3)},{whole(3, 0)})', lambda: f'Tuples({{{xs(3)},{xs(2)},{xs(2)}}})', lambda: f'IntegerPartitions({whole(9, 0)})', lambda: f'IntegerPartitions({whole(12, 0)},{size()})', lambda: f'IntegerPartitions({whole(15, 0)},{size()},{{{",".join(map(str, sorted(R.sample(range(1, 9), 3))))}}})', lambda: f'FrobeniusSolve({{{",".join(str(whole(9, 2)) for _ in range(3))}}},{whole(30, 0)})'])()
def of_decimals():
    one = 'Gamma LogGamma Erf Erfc Erfi Zeta ExpIntegralEi LogIntegral SinIntegral CosIntegral SinhIntegral CoshIntegral FresnelC FresnelS ProductLog Factorial Factorial2 HarmonicNumber PolyGamma CatalanNumber Fibonacci LucasL'.split()
    return pick([lambda: f'{pick(one)}({decimal()})', lambda: f'{pick(one)}({decimal()})', lambda: f'{pick(one[:19])}({decimal(4)}+{abs(float(decimal(4)))}*I)', lambda: f'{pick(["BesselJ", "BesselI", "BesselY", "BesselK"])}({pick([str(whole(5, 0)), decimal(3)])},{abs(float(decimal()))})', lambda: f'{pick(["Beta", "Binomial", "Pochhammer", "Gamma"])}({decimal(6)},{abs(float(decimal(6)))})', lambda: f'{pick(["LegendreP", "ChebyshevT", "ChebyshevU"])}({decimal(4)},{R.uniform(-.9, .9):.2f})', lambda: f'{pick(["HermiteH", "LaguerreL"])}({decimal(4)},{decimal(2)})', lambda: f'Zeta({decimal(6)},{abs(float(decimal(6)))})', lambda: f'InverseErf({R.uniform(-1, 1):.4f})', lambda: f'{pick(["LegendreP", "ChebyshevT", "HermiteH", "LaguerreL"])}({whole(20, 0)},{decimal(2)})'])()

def of_gaussian():
    z = lambda most=12: f'{whole(most)}{pick("+-")}{whole(most, 1)}*I'
    return pick([lambda: f'FactorInteger({whole(900)},GaussianIntegers->True)', lambda: f'PowerMod({z()},{whole(9, 1)},{pick([z(), str(whole(40, 2))])})', lambda: f'SquareFreeQ({z(30)})', lambda: f'GCD({z(40)},{z(40)})', lambda: f'PrimeQ({z(20)})', lambda: f'PowerMod({whole(60)},1/2,{whole(300, 2)})'])()
def of_elliptic(): return pick([lambda: f'EllipticE({decimal(1.5)},{decimal(.9)})', lambda: f'EllipticF({decimal(1.5)},{decimal(.9)})', lambda: f'EllipticPi({decimal(.9)},{decimal(.9)})', lambda: f'EllipticPi({decimal(.9)},{decimal(1.5)},{decimal(.9)})', lambda: f'EllipticK({decimal(.9)})', lambda: f'Bessel{pick("JYIK")}({2 * whole(4) + 1}/2,{abs(float(decimal()))})'])()

KINDS = [(of_two, 300), (of_wholes, 300), (of_primes, 300), (of_digits, 300), (counted, 400), (chosen, 300), (of_decimals, 500), (of_gaussian, 150), (of_elliptic, 150)]
def inputs():
    lines = pathlib.Path('tools/integers_inputs.txt').read_text(encoding='utf-8').rstrip('\n').split('\n') + systematic()
    seen = set(lines)
    for kind, many in KINDS:
        left = many
        while left:
            x = kind()
            if x not in seen: seen.add(x); lines.append(x); left -= 1
    return list(dict.fromkeys(lines))

if __name__ == '__main__':
    path = pathlib.Path('symbloo/integers/reference.txt')
    write_table(inputs(), path, sys.argv[1])
    # A long line is broken at a blank, and there are no others.
    rows = [line.split('\t') for line in path.read_text(encoding='utf-8').splitlines()]
    path.write_text(''.join(f'{x}\t{y.replace(" ", "")}\n' for x, y in rows), encoding='utf-8', newline='\n')
