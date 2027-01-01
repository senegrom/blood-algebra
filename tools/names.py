# Writes symbloo/term/names.blood from symbloo/term/names.txt, from the top folder. A line there is a name and its marks.
MARKS = ['Flat', 'Orderless', 'OneIdentity', 'Listable', 'NumericFunction', 'HoldFirst', 'HoldRest', 'HoldAllComplete', 'SequenceHold', 'NHoldFirst', 'NHoldRest', 'Constant']
BOTH = {'HoldAll': ['HoldFirst', 'HoldRest'], 'NHoldAll': ['NHoldFirst', 'NHoldRest']}

def upper(name):
    """LogGamma -> LOG_GAMMA, as Blood writes its constants."""
    out = ''
    for i, c in enumerate(name):
        if i and c.isupper() and (name[i - 1].islower() or name[i - 1].isdigit() or i + 1 < len(name) and name[i + 1].islower()): out += '_'
        out += c.upper()
    return out

rows = [l.split() for l in open('symbloo/term/names.txt', encoding='utf-8') if l.strip()]
names = [r[0] for r in rows]
assert len(set(names)) == len(names) and len({n.lower() for n in names}) == len(names), 'a name is there twice'
# The reader halves the list until it has the name, and the order of expressions is that of the alphabet.
assert names == sorted(names, key=str.lower), 'the names are not in the order of the alphabet'
taken, consts = {}, []
for n in names:
    c = upper(n)
    # A single letter would hide too easily among other names.
    if len(c) == 1: c = {'D': 'DERIVE', 'E': 'EULER', 'N': 'NUMERIC'}[c]
    assert c not in taken, (c, taken.get(c), n)
    taken[c] = n; consts.append(c)
out = ['/// The names that the library knows, by number. Written by `tools/names.py` from `names.txt`: change that one. The names and their marks are those of Symja.', 'namespace symbloo', '']
out += [f'pub const {c}: u32 = {i}' for i, c in enumerate(consts)]
out += [f'const KNOWN: u32 = {len(names)}', '', '/// What a name does with its arguments.']
out += [f'pub const IS_{upper(m)}: u32 = {1 << i}' for i, m in enumerate(MARKS)]
out += ['', f'const KNOWN_NAMES: [(str, u32); {len(names)}] = [']
for r in rows:
    marks = 0
    for m in r[1:]:
        for x in BOTH.get(m, [m]): marks |= 1 << MARKS.index(x)
    out.append(f'    ("{r[0]}", {marks}),')
out += [']', '']
open('symbloo/term/names.blood', 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
print(len(names), 'names')
