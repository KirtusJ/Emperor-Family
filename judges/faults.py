#!/usr/bin/python3
"""Would the judges notice a mistake? Changes one sign or number in emperor.txt or splendida.txt, and asks them again.
   python3 -I judges/faults.py emperor|splendida [EVERY]     EVERY: only each so-manyth change
A change that nobody notices is printed. It is either no mistake (the program still answers the same), or a gap."""
import re, subprocess, sys, os
which, every = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 1
root = '/home/claude/agents/join/'
H, J = '/home/claude/now/Humboldt/humboldt', root + 'work/target/release/judge'
w = root + f'work/faults-{which}'
os.makedirs(w, exist_ok=True); os.chdir(w)
EX = '/home/claude/now/Emperor/languages/x86-64/fold/examples/'
sets = {'emperor': [('threshold', 7, 2000, []), ('typing', 7, 0, []), ('refusals', 7, 3000, [EX + 'pair-sysv.bin', EX + 'pair-windows.bin']), ('bodies', 7, 150, [])],
        'splendida': [('threshold', 7, 2000, []), ('typing-proofs', 7, 0, []), ('tables', 7, 3000, []), ('proofs', 7, 2500, []), ('certificates', 7, 2500, []), ('inputs', 7, 1500, [])]}[which]
for k, seed, n, more in sets:
    c = subprocess.run([J, 'cases', k, str(seed), str(n), *more], capture_output=True, check=True).stdout
    open(k, 'wb').write(c)
    open(k + '.rust', 'wb').write(subprocess.run([J, 'answers'], input=c, capture_output=True, check=True).stdout)
for f in ('emperor', 'splendida'): open(f + '.txt', 'w').write(open(root + f'tools/{f}.txt').read())
open('batch.txt', 'w').write(open(root + 'judges/batch.txt').read())
text = open(f'{which}.txt').read()

SIGNS = {'==': ['!='], '!=': ['=='], '<=': ['<'], '>=': ['>'], '<': ['<='], '>': ['>='], ' and ': [' or '], ' or ': [' and '],
         '+': ['-'], '-': ['+'], '&': ['|'], '|': ['&'], '^': ['|'], '<<': ['>>'], '>>': ['<<'], '*': ['+'], '/': ['*'], '%': ['/'], '+=': ['-=']}
changes = []
at = 0
for line in text.split('\n'):
    body = line.split('#')[0]
    if body.startswith('data'):
        if ' = "' not in body:
            for m in re.finditer(r'\b[0-9a-f]{2}\b', body[body.index('='):]):
                p = at + body.index('=') + m.start(); changes.append((p, 2, '%02x' % ((int(m[0], 16) + 1) & 255)))
    elif body.strip():
        strings = [m.span() for m in re.finditer(r'"(?:[^"\\]|\\.)*"', body)]
        inside = lambda i: any(a <= i < b for a, b in strings)
        for m in re.finditer(r'<<|>>|<=|>=|==|!=|\+=|-=| and | or |[<>+*/%&|^-]', body):
            if not inside(m.start()):
                for r in SIGNS.get(m[0], []): changes.append((at + m.start(), len(m[0]), r))
        for m in re.finditer(r"(?<![\w.'])(0x[0-9a-f]+|\d+)\b", body):
            if not inside(m.start()): changes.append((at + m.start(), len(m[0]), str(int(m[0], 0) + 1)))
        for a, b in strings:
            for m in re.finditer(r'\\x[0-9a-f]{2}', body[a:b]): changes.append((at + a + m.start(), 4, '\\x%02x' % (int(m[0][2:], 16) ^ 1)))
        for m in re.finditer(r'\bnot (?=\w)', body):
            if not inside(m.start()): changes.append((at + m.start(), 4, ''))
    at += len(line) + 1
noticed = refused = 0
open_ = []
for i, (p, n, r) in enumerate(changes[::every]):
    open(f'{which}.txt', 'w').write(text[:p] + r + text[p + n:])
    if subprocess.run([H, 'make', 'batch.txt'], capture_output=True).returncode: refused += 1; continue
    for k, *_ in sets:
        q = subprocess.run([H, 'run', 'batch.hb', k, '--steps', '20000000000', '--memory', '1000000000', '--output', 'ours'], capture_output=True)
        if q.returncode or open('ours', 'rb').read() != open(k + '.rust', 'rb').read(): noticed += 1; break
    else:
        l = text.count('\n', 0, p) + 1
        s = text.rfind('\n', 0, p) + 1
        open_.append(l); print(f'NOT NOTICED line {l}: {text[p:p + n]!r} -> {r!r} at {p - s}: {text.split(chr(10))[l - 1].strip()}', flush=True)
print(f'{which}: {len(changes[::every])} changes, {refused} not even a program, {noticed} noticed, {len(open_)} not noticed')
