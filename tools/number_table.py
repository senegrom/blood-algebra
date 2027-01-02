# Writes symbloo/number/reference.txt, from the top folder: what Python's own whole numbers and fractions give for numbers of all sizes, and SymPy 1.14 for prime numbers.
import random,math,sys
from fractions import Fraction as F
r=random.Random(20261229); out=[]
def n(bits): return r.choice((-1,1))*r.getrandbits(bits)
sizes=[1,3,8,31,32,62,63,64,65,100,128,200,500,1500]
edge=[0,1,-1,2,2**31,2**32,2**62,2**63-1,-2**63+1,2**63,-2**63,-2**63-1,2**64-1,2**64,2**64+1]
pairs=[(a,b) for a in edge for b in edge]+[(n(r.choice(sizes)),n(r.choice(sizes))) for _ in range(500)]
def quot(a,b): q=abs(a)//abs(b); return q if (a<0)==(b<0) else -q
for a,b in pairs:
    out.append(f'pair {a} {b} {a+b} {a-b} {a*b} '+(f'{quot(a,b)} {a-b*quot(a,b)} {a//b} {a%abs(b)}' if b else '- - - -')+f' {math.gcd(a,b)}')
for _ in range(120):   # with a large common part
    g=abs(n(r.choice(sizes)))+1; a,b=g*n(r.choice(sizes)),g*n(r.choice(sizes)); out.append(f'gcd {a} {b} {math.gcd(a,b)}')
def root(x,k):
    lo,hi=0,1<<(x.bit_length()//k+1)
    while lo<hi:
        m=(lo+hi+1)//2
        if m**k<=x: lo=m
        else: hi=m-1
    return lo
for _ in range(150):
    k=r.choice((1,2,3,4,5,7,10,64,65)); b=abs(n(r.choice((2,5,20,40,90)))); x=max(b**k+r.choice((-1,0,0,1)),0) if k<20 or b<2**20 else abs(n(300)); out.append(f'root {x} {k} {root(x,k)}')
def one(): return F(n(r.choice(sizes)),abs(n(r.choice(sizes)))+1)
def show(x): return f'{x.numerator}/{x.denominator}' if x.denominator>1 else f'{x.numerator}'
def double(x):
    try: return x.numerator/x.denominator
    except OverflowError: return math.inf if x>0 else -math.inf
fs=[(one(),one()) for _ in range(300)]+[(F(1,3),F(-1,3)),(F(1,6),F(1,10)),(F(0),F(5,7)),(F(5,2),F(7,2)),(F(-5,2),F(-7,2))]
for a,b in fs:
    out.append(f'fraction {show(a)} {show(b)} {show(a+b)} {show(a-b)} {show(a*b)} '+(show(a/b) if b else '-')+f' {(a>b)-(a<b)} {a.__floor__()} {a.__ceil__()} {round(a)} {double(a).hex()}')
special=[F(1,2**1074),F(1,2**1075),F(3,2**1075),F(3,2**1076),F(2**53+1),F(2**53+3),F(2**1024),F(2**1024-2**970),F(2**1024-2**970-1),F(2**1023),F(1,2**1022),F(2**52-1,2**1074),F(2**53-1,2**1075),F(10)**400/(3*F(10)**399),F(1,10),F(1,3),F(-1,7),F(1,2**1080)]
for x in special+[F(n(60),2**r.randrange(1,1140)) for _ in range(150)]+[F(n(1100),abs(n(r.randrange(1,1100)))+1) for _ in range(100)]:
    out.append(f'double {show(x)} {double(x).hex()}')
for t,v in (('0.1',F(1,10)),('-0.25',F(-1,4)),('1.5e-3',F(3,2000)),('2E3',F(2000)),('.5',F(1,2)),('-.5',F(-1,2)),('7.',F(7)),('+3/6',F(1,2)),('12/8',F(3,2)),('1.0e0',F(1)),('100000000000000000000000.5',F(200000000000000000000001,2))): out.append(f'reads {t} {show(v)}')
from sympy import isprime,nextprime,prevprime,factorint,primepi,prime,randprime
from sympy.functions.combinatorial.numbers import kronecker_symbol
import sympy.core.random as sr
sr.seed(20261230)
# Products of two and three primes that pass the test of Miller and Rabin for many bases, among them that of F. Arnault for all primes below 307, and Carmichael numbers.
a=29674495668685510550154174642905332730771991799853043350995075531276838753171770199594238596428121188033664754218345562493168782883
liars=[561,1729,294409,2047,3215031751,341550071728321,3825123056546413051,318665857834031151167461,3317044064679887385961981,1518500279**2,1518500279*1518500293,2323667950275868561,2305843009213693969,a*(313*(a-1)+1)*(353*(a-1)+1),(2**89-1)**2]
for x in list(range(-3,60))+liars+[a,2635249153387078777,2**127-1,2**521-1,2**127+1]+[abs(n(k))|1 for k in (20,40,62,63,64,65,78,79,80,128,200) for _ in range(12)]+[randprime(2**(k-1),2**k) for k in (11,33,62,63,64,65,77,78,79,128,300) for _ in range(3)]:
    out.append(f'prime {x} {int(isprime(x))}')
    if 3<x<2**200: out.append(f'next {x} {nextprime(x)} {prevprime(x)}')
def factors(x): return ' '.join(f'{p} {e}' for p,e in sorted(factorint(x).items()))
for x in list(range(1,40))+[2**64+1,2**70,10**30,1021**2,1021**3*1031**2,1031**2,math.factorial(60),1048573*1048583,1000003**3,(10**9+7)**2]+[abs(n(k))+1 for k in (15,30,50,60) for _ in range(12)]+[randprime(2**(k-1),2**k)*randprime(2**(m-1),2**m) for k,m in ((11,11),(12,30),(20,20),(25,60),(28,28),(31,33),(32,90)) for _ in range(3)]: out.append(f'factors {x} {factors(x)}'.rstrip())
for x in [0,1,2,3,4,5,10,100,1000,7919,7920,10**6,10**8,2**31-1]+[r.randrange(10**r.randint(1,7)) for _ in range(25)]: out.append(f'count {x} {primepi(x)}')
for x in [1,2,3,9,10,11,100,1000,10**5]+[r.randrange(1,10**r.randint(1,6)) for _ in range(20)]: out.append(f'at {x} {prime(x)}')
for _ in range(120):
    x,e,m=n(r.choice((3,30,64,200))),abs(n(r.choice((1,4,20,64,150)))),abs(n(r.choice((1,5,31,64,130))))+1
    try: back=pow(x,-e,m)
    except ValueError: back='-'
    out.append(f'power {x} {e} {m} {pow(x,e,m)} {back}')
for _ in range(200): x,m=n(r.choice((2,5,31,64,100))),n(r.choice((2,5,31,64,100))); out.append(f'jacobi {x} {m} {kronecker_symbol(x,m)}')
open('symbloo/number/reference.txt','w',encoding='utf-8',newline='\n').write('\n'.join(out)+'\n'); print(len(out),'lines',sum(map(len,out))//1024,'KB')
