# Writes symbloo/number/reference.txt, from the top folder: what Python's own whole numbers and fractions give for numbers of all sizes.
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
open('symbloo/number/reference.txt','w',encoding='utf-8',newline='\n').write('\n'.join(out)+'\n'); print(len(out),'lines',sum(map(len,out))//1024,'KB')
