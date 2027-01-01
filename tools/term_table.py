# Writes symbloo/term/reference.txt anew, from the top folder: each line there has something to ask, and behind it what Symja 3.2.0 answers. New questions can be added without an answer.
# It needs Java 21 or newer, and a folder with the jars of org.matheclipse:matheclipse-core:3.2.0 and of all that it rests on:   python tools/term_table.py FOLDER
import subprocess, sys

TABLE = 'symbloo/term/reference.txt'

def split(full):
    """The arguments of List(...), at its own commas."""
    parts, depth, start = [], 0, 5
    for i, c in enumerate(full):
        depth += (c in '([') - (c in ')]')
        if c == ',' and depth == 1 or i == len(full) - 1: parts.append(full[start:i].strip()); start = i + 1
    return parts

rows = [line.split('\t') for line in open(TABLE, encoding='utf-8').read().splitlines()]
ask = {'read': lambda r: 'read\t' + r[1], 'write': lambda r: 'work\t' + r[1], 'order': lambda r: f'work\t{{{r[1]}, {r[2]}, Order({r[1]}, {r[2]})}}'}
said = subprocess.run(['java', '-Xmx1200m', '-cp', sys.argv[1] + '/*', 'tools/AskSymja.java'], input='\n'.join(ask[r[0]](r) for r in rows) + '\n', stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, encoding='utf-8', check=True)
out = []
for r, answer in zip(rows, said.stdout.split('\n'), strict=False):
    text, full = answer.split('\t')
    assert text != '!', f'Symja has no answer to {r[1:]}: {full}'
    # What is a pattern with a name everywhere else has a name of its own in this version if it stands for several.
    full = full.replace('PatternSequence(', 'Pattern(')
    out.append('\t'.join(['read', r[1], full] if r[0] == 'read' else ['write', full, text] if r[0] == 'write' else ['order', *split(full)]))
assert len(out) == len(rows), 'Symja stopped early'
open(TABLE, 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
print(len(out), 'lines,', sum(map(len, out)) // 1024, 'KB')
