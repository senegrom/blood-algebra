# Writes algebra/poly/reference.txt, from the top folder: what SymPy 1.14.0 gives for polynomials in one to nine letters.
import random
from sympy import ring, ZZ, sympify
r=random.Random(20261229); out=[]; NAMES='abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
rings={n:ring(list(NAMES[:n]),ZZ)[0] for n in range(1,41)}
def text(p):
    s=''
    for m,c in p.terms():
        fs=[NAMES[i] if e==1 else f'{NAMES[i]}^{e}' for i,e in enumerate(m) if e]
        if abs(c)!=1 or not fs: fs.insert(0,str(abs(c)))
        s+=('-' if c<0 else '+' if s else '')+'*'.join(fs)
    return s or '0'
def poly(n,terms,degree,bits,only=None):
    p=rings[n].zero
    for _ in range(terms): p+=rings[n]({tuple(r.randrange(degree+1) if only is None or i in only else 0 for i in range(n)):ZZ(r.choice((-1,1))*r.randrange(1,2**bits+1))})
    return p
def read(n,t): R=rings[n]; return R.from_expr(sympify(t.replace('^','**'),locals={NAMES[i]:s for i,s in enumerate(R.symbols)}))
def add(kind,n,*parts): out.append(' '.join([kind,str(n)]+[text(p) if hasattr(p,'terms') else str(p) for p in parts]))
def positive(p): return -p if p and p.LC<0 else p

# Sums, products, quotients: with coefficients of one word, about one word, and several, and with one to forty letters.
for k in range(260):
    n=r.choice((1,1,2,3,4,5,6,8,9,12)) if k<240 else 40
    size=lambda: (r.choice((0,1,2,3)),2,r.choice((130,400))) if k%6==5 else (r.choice((1,2,3,5,8)),r.choice((1,2,4,9,60)),r.choice((1,3,20,31,32,33,60,62,63,64,65)))
    a,b=poly(n,*size()),poly(n,*size())
    if k%10==0: b=-a+poly(n,1,1,3)
    if k%10==1: b=a
    add('sum',n,a,b,a+b,a-b,a*b)
for k in range(150):
    n=r.choice((1,2,3,4,5,8)); a,b=poly(n,r.randrange(1,9),r.choice((1,2,5)),r.choice((1,10,40,64))),poly(n,r.randrange(1,7),r.choice((1,2,5)),r.choice((1,10,40,64)))
    if not a or not b: continue
    c=a*b if k%3 else a*b+poly(n,1,3,2) if k%2 else a
    q,rest=c.div(b); add('quotient',n,c,b,'-' if rest else q)
for m,d in ((100,1),(60,12),(90,10)): R=rings[1]; x=R.gens[0]; add('quotient',1,x**m-1,x**d-1,(x**m-1).exquo(x**d-1))   # with more terms than there were
for k in range(120):
    n=r.choice((1,2,3,5,6)); p,j=poly(n,r.randrange(1,9),r.choice((1,2,5,9)),r.choice((1,5,30,64,200))),r.randrange(n); v=r.choice((0,1,-1,2,-3,7,10**6,-10**20)); q=poly(n,r.randrange(1,4),2,3); e=r.randrange(5)
    x=rings[n].gens; add('letters',n,p,j,v,p.evaluate(x[j],v).set_ring(rings[n]) if n>1 else rings[n](p.evaluate(x[j],v)),q,p.compose(x[j],q),p.diff(x[j]),e,q**e,p.content())

# Common divisors: of what has one by the way it is made, and of what has none; with powers, whole numbers, letters that only one of them has, and first coefficients that are not simple.
def common(n,a,b): add('gcd',n,a,b,positive(a.gcd(b)))
for k in range(420):
    n=r.choice((1,1,2,2,3,3,4,5,6,9)); most=(1,2,3,5,8) if n<3 else (1,2,3) if n==3 else (1,1,2)
    size=lambda: (r.randrange(1,7 if n<4 else 5),r.choice(most),r.choice((1,2,5,20,62,64,90) if n<3 else (1,2,5,20)))
    g,a,b=poly(n,*size()),poly(n,*size()),poly(n,*size())
    if k%4==0: g=rings[n].one
    if k%5==0: g=g*poly(n,r.randrange(1,4),2,3,only=[r.randrange(n)])
    if k%7==0: a=a*a
    if k%11==0: b=b*g
    if k%13==0: a=a*r.choice(rings[n].gens)**2*6; b=b*r.choice(rings[n].gens)*4
    common(n,a*g,b*g if k%17 else a*g*r.randrange(-3,4))
P,P2=2**61+15,2**61+21   # the first primes of the library: here they divide first coefficients, contents, or everything but one number
for n,a,b in ((1,f'{P}*a^2+a+1',f'{P}*a+1'),(1,f'({P}*a^2+a+1)*(a-3)',f'({P}*a^2+a+1)*(a+7)'),(2,f'({P}*a*b+a+1)*(a-b)',f'({P}*a*b+a+1)*(a+b^2)'),(2,f'(a+{P}*b)*(a-1)',f'(a+{P}*b)*(b-1)'),(2,f'(a+{P}*b)*(a-1)',f'a*(b-1)'),(2,'a^2-b^2',f'a+{P-1}*b'),
    (3,'(a*b+a*c+1)*(a+b)','(a*b+a*c+1)*(a+c)'),(3,'(b+c)*(a*b+a*c+1)','(b+c)*(a+1)'),(3,'(b+c)*(b-c)*(a^2+b)','(b+c)*(b-c)*(a^2+c)*(a+1)'),(2,'(a^30+b^20+1)*(a-b)','(a^30+b^20+1)*(a^5+b)'),(4,'(a+b+c+d)^4','(a+b+c+d)^3*(a-b)'),(2,'a^100-b^100','a^70-b^70'),
    (2,f'({P2}*a*b+a+{P})*(a-b)',f'({P2}*a*b+a+{P})*(a+b^2)'),(1,f'({P}*a^2+{P2}*a+{P*P2})*(a-3)',f'({P}*a^2+{P2}*a+{P*P2})*(a+7)')): common(n,read(n,a),read(n,b))

# Irreducible factors.
def factors(p):
    c,fs=p.factor_list(); c=int(c); done=[]
    for g,e in fs:
        if g.LC<0: g=-g; c*=(-1)**e
        done.append(f'{text(g)}^^{e}')
    add('factors',p.ring.ngens,p,c,*sorted(done))
def kinds(n): return (r.randrange(1,6 if n<3 else 5),r.choice((1,2,3,4) if n==1 else (1,2,3) if n<3 else (1,1,2)),r.choice((1,2,5,12)))
for k in range(330):
    n=r.choice((1,1,2,2,3,3,4,5)); p=rings[n].one
    for _ in range(r.choice((1,1,2,2,2,3,3,4))): p*=(poly(n,*kinds(n)) or 1)**r.choice((1,1,1,1,2,3 if n<3 else 1))
    factors(p)
for t in ('a^12-1','a^30-1','a^24+1','a^4+4','a^4+1','a^105-1','a^60-1','a^8-40*a^6+352*a^4-960*a^2+576','a^16-136*a^14+6476*a^12-141912*a^10+1513334*a^8-7453176*a^6+13950764*a^4-5596840*a^2+46225','a^6-9*a^4-4*a^3+27*a^2-36*a-23','2*a^5-10*a+5','a^5-a-1','a^10-1024',
    'a^20+a^10+1','a^36+a^18+1','(a^2-2)^3*(a^2-3)^2','(a+10^30)*(a-10^30)*(a^2+10^40+1)','(3*a+1)*(5*a+2)*(7*a+3)*(11*a+4)*(13*a+5)*(17*a+6)',f'({P}*a+1)*(a-1)',f'(a^2+{P})*(a^2-{P})','-6','12*a^3','(a^10+a+1)*(a^10-a+1)*(a^9+3)',
    'a^360-12','a^360-1','a^720+1','a^60-2^60','a^6-27','a^12-12^6',f'-{2**63}*a+1',f'-a^2-{2**63}',f'-{2**64+1}*a-{2**127}','(a^105-1)*(a+2)','(a^40+a+3)*(a^45-a^2+7)'): factors(read(1,t))   # with a very great number of factors modulo each prime, and with what needs more room with the other sign
for n,t in ((2,'a^4-b^4'),(2,'a^4+4*b^4'),(2,'a^6-b^6'),(2,'a^2-b'),(2,'a^2-b^3'),(2,'a^2*b^2-1'),(2,'(a^2-b)*(a^2-b-1)'),(2,'(a*b-1)*(a*b+1)*(a-b)*(a+b)'),(2,'((b-1)*(b-2)*a^2+1)*((b+1)*(b+2)*a^2-b)'),(3,'a^3+b^3+c^3-3*a*b*c'),(3,'(a+b+c)^3-a^3-b^3-c^3'),(3,'((b+c)*a^2+b*c)*((b-c)*a^2+1)'),
    (3,'(b^2*c^2*a^2+2*a+b)*(b*c*a^2-3*a-c)*(b*a+c)'),(4,'a*b*c*d+a*b+c*d+1'),(4,'(a+b+c+d+1)*(a-b-c-d-1)*(a^2+b*c*d)'),(2,'(6*b*a^2+10*a+15)*(10*b*a^2-6*a+9)'),(2,'(2*b*a+1)*(3*b*a+2)*(4*b*a+3)'),(3,'a^2+b^2+c^2-2*a*b-2*a*c-2*b*c'),(6,'(a*d-b*c)*(a*f-b*e)*(c*f-d*e)'),
    (5,'(a+b*c)^2*(a-d*e)^3*(b+e)'),(2,'a^2*b+a*b^2+a+b'),(2,f'({P}*a+b)*(a-{P}*b)'),
    (2,f'(3*a+{P2}*b)*(5*a+{P}*b^3)*(a-{P*P2}*b^2)'),(3,f'(a^2*b+{P2}*c+a)*(a-{P}*b*c+7)')): factors(read(n,t))

# Quotients in lowest terms.
def low(a,b): g=a.gcd(b); a,b=a.exquo(g),b.exquo(g); return (-a,-b) if b.LC<0 else (a,b)
for k in range(120):
    n=r.choice((1,2,3,5)); size=lambda: (r.randrange(1,5),r.choice((1,2)),r.choice((1,2,5,20)))
    a,b,c,d,g=[poly(n,*size()) or rings[n].one for _ in range(5)]
    if k%4==0: d=b
    if k%3==0: b,d=b*g,d*g
    if k%9==0: c,d=-a,b
    add('ratio',n,a,b,c,d,*low(a*d+b*c,b*d),*low(a*c,b*d),*low(a*d,b*c))
open('algebra/poly/reference.txt','w',encoding='utf-8',newline='\n').write('\n'.join(out)+'\n'); print(len(out),'lines',sum(map(len,out))//1024,'KB')
