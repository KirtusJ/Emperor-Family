#!/usr/bin/python3
"""Is what the command makes of a rule what the rule means? Asks `family rule` for the table and compares it with a second
reader of rules, written in Python from the help text, and with counting done directly on random inputs, without states.
   python3 -I judges/rules.py FAMILY SEED N"""
import random, re, subprocess, sys, os, collections
family, seed, n = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
R = random.Random(seed)
tmp = f"/home/claude/agents/join/work/rules-{seed}.ft01"

# ---- the second reader
CHAR = rb"(?:[ -\[\]-~]|\\[nrt0\\'\"]|\\x[0-9a-fA-F]{2})"
BYTE = rb"(?:'(?:(?!')" + CHAR + rb")'|0x[0-9a-fA-F]+|[0-9]+)(?=[ \t\r\n#]|$)"
GAP = rb"(?:[ \t\r\n]|#[^\n]*(?:\n|$))*"
ESC = {b'n': 10, b'r': 13, b't': 9, b'0': 0, b'\\': 92, b"'": 39, b'"': 34}
def char(m):
    if m[:1] != b'\\': return m[0]
    if m[1:2] == b'x': return int(m[2:], 16)
    return ESC[m[1:]]
def byte(m):
    if m[:1] == b"'": return char(m[1:-1])
    v = int(m, 16) if m[:2] == b'0x' else int(m)
    return v if v < 256 else None
ARGS = dict(byte=1, range=2, mask=2, edge=2, span=2, escape=2, pair=2, triple=3, abab=2)
ARGS['mask!'] = 2
def read(t):
    """(kind, arguments) or None"""
    m = re.fullmatch(GAP + rb"([A-Za-z_][A-Za-z_0-9]*)" + GAP + rb":" + GAP + rb"u32" + GAP + rb"<(=?)" + GAP + rb"(0x[0-9a-fA-F]+|[0-9]+)" + GAP, t)
    if m:
        v = int(m[3], 16) if m[3][:2] == b'0x' else int(m[3])
        v -= m[2] == b''
        if not 0 <= v < 2**32 or m[1] in (b'result', b'keep', b'u32') or len(m[1]) > 63: return None
        return 'at most', v
    m = re.fullmatch(GAP + rb'text' + GAP + rb'"((?:(?!")' + CHAR + rb')+)"' + GAP, t)
    if m:
        s = bytes(char(c) for c in re.findall(CHAR, m[1]))
        return ('text', s) if len(s) <= 256 else None
    m = re.match(GAP + rb"([A-Za-z0-9_!]+)", t)
    if not m: return None
    kind = m[1].decode()
    if kind not in ARGS: return None
    rest, a = t[m.end():], []
    for i in range(ARGS[kind]):
        # what follows the word or a byte has to be a gap, unless a quote or digit can begin anyway
        m = re.match(GAP + b"(" + BYTE + b")", rest)
        if not m: return None
        v = byte(m[1])
        if v is None: return None
        a.append(v)
        rest = rest[m.end():]
    if not re.fullmatch(GAP, rest): return None
    if kind in ('range', 'edge') and a[0] > a[1]: return None
    if kind in ('pair', 'triple'): return 'text', bytes(a)
    if kind == 'abab': return 'text', bytes(a * 2)
    return kind, a

# ---- counting by the meaning alone
def count(kind, a, d):
    if kind == 'byte': return d.count(a[0])
    if kind == 'range': return sum(a[0] <= c <= a[1] for c in d)
    if kind == 'mask': return sum(c & a[0] == a[1] for c in d)
    if kind == 'mask!': return sum(c & a[0] != a[1] for c in d)
    if kind == 'text': return sum(d.startswith(a, i) for i in range(len(d)))
    if kind == 'edge':
        return len(re.findall(b'[' + re.escape(bytes([a[0]])) + b'-' + re.escape(bytes([a[1]])) + b']+', d, re.S))
    if kind == 'span':
        if a[0] == a[1]: return d.count(a[0]) // 2
        return sum(a[0] in piece for piece in d.split(bytes([a[1]]))[:-1])
    if kind == 'escape':
        e, t = re.escape(bytes([a[0]])), bytes([a[1]])
        if a[0] == a[1]: return len(re.findall(e + b'.?', d, re.S))
        return re.sub(e + b'.?', b'', d, flags=re.S).count(t) if e[-1:] != t else None
    raise 0
def machine(t):
    assert t[:4] == b'FT01'
    at, rows = 5, []
    for s in range(t[4] + 1):
        row = []
        while len(row) < 256:
            assert t[at] >= len(row)
            row += [(t[at + 1], t[at + 2])] * (t[at] + 1 - len(row)); at += 3
        rows.append(row)
    assert at == len(t)
    return rows
def runs(rows, d):
    s = c = 0
    for b in d: s, e = rows[s][b]; c += e
    return c

# ---- rules, right ones and spoiled ones
def one_byte():
    v = R.choice([R.randrange(256), R.randrange(32, 127), 10, 13, 0, 255, 92, 39, 34, 32])
    r = R.randrange(4)
    if r == 0: return str(v)
    if r == 1: return R.choice(['0x%02x', '0x%X', '0x%x']) % v
    if r == 2 or not 32 <= v < 127 or v in (39, 92):
        for k, x in ESC.items():
            if x == v and R.random() < .8: return "'\\%s'" % k.decode()
        return "'\\x%02x'" % v
    return "'%c'" % v
def gap(least=1):
    return ''.join(R.choice([' ', ' ', ' ', '\t', '\n', '\r\n', ' # a remark\n']) if R.random() < .3 else ' ' for _ in range(least + (R.random() < .1)))
def rule():
    k = R.choice(list(ARGS) + ['text', 'text', 'x', 'x'])
    if k == 'x':
        v = R.choice([R.randrange(2**32), R.randrange(300), 2**32 - 1, 2**32, 2**32 - R.randrange(1, 200), 0])
        return R.choice(['x', 'ns', 'n', 'budget_2', 'u32', 'keep', 'result', 'X' * R.randrange(60, 67)]) + gap(0) + ':' + gap(0) + 'u32' + gap(0) + R.choice(['<', '<=', '<=', '<=']) + gap(0) + R.choice(['%d', '0x%x']) % v
    if k == 'text':
        L = R.choice([1, 2, 3, 4, 4, 5, 6, 8, 30, 255, 256, 257]) if R.random() < .3 else R.randrange(1, 6)
        chars = R.choice(['ab', 'abc', '\r\n', 'GET /x'])
        body = ''.join(R.choice(chars) for _ in range(L)).replace('\r', '\\r').replace('\n', '\\n')
        if R.random() < .2: body += '\\"\\\\\\x80'
        return 'text' + gap() + '"' + body + '"'
    a = [one_byte() for _ in range(ARGS[k])]
    if len(a) > 1 and R.random() < .3: a[1] = a[0]
    if len(a) > 2 and R.random() < .3: a[2] = a[0]
    return k + ''.join(gap() + x for x in a)
def spoiled(t):
    for _ in range(R.randrange(1, 3)):
        i = R.randrange(len(t) + 1)
        c = R.choice(list(" '\"\\x0:<=!#u32\n") + [chr(R.randrange(32, 127)), 'pair', '256', '0x'])
        t = R.choice([t[:i] + c + t[i:], t[:i] + t[i + 1:], t[:i] + c + t[i + 1:], t[:i]])
    return t

# Rules at the edge of what is one: edges.txt, every byte in every form, and long names and texts. Always asked first
EDGES = [l.replace('¶', '\n').replace('→', '\t').replace('␍', '\r') for l in open('/home/claude/agents/join/judges/edges.txt', newline='').read().split('\n')[:-1]]
EDGES += ['byte %d' % v for v in list(range(258)) + [300, 65536, 2**32, 2**32 + 5, 2**40, 2**40 + 5, 2**64, 2**64 + 5]] + ['byte 0x%x' % v for v in range(258)] + ["byte '\\x%02X'" % v for v in range(256)]
for v in list(range(1, 128)) + [233]: EDGES += ["byte '%c'" % v, "byte '\\%c'" % v, 'text "a%c"' % v, 'text "a\\%c"' % v]
EDGES += ['x' * 63 + ': u32 <= 5', 'x' * 64 + ': u32 <= 5', 'text "%s"' % ('ab' * 128), 'text "%s"' % ('ab' * 128 + 'a'), 'text "%s"' % ('ab' * 127 + 'a'), 'text "%s"' % ('a' * 256), 'text "%s"' % ('a' * 255 + 'b')]
tally = collections.Counter()
different = 0
for i in range(len(EDGES) + n):
    if i < len(EDGES): t = EDGES[i]
    else:
        t = rule()
        if R.random() < .4: t = spoiled(t)
    t = t.replace('\0', '')
    want = read(t.encode())
    if t == '' : continue
    if different and 'first' in sys.argv: break
    if os.path.exists(tmp): os.remove(tmp)
    if t.startswith('-') or len(t) < 2:
        open(tmp + '.txt', 'w').write(t)
        r = subprocess.run([family, 'rule', '--rule', tmp + '.txt', '--policy', tmp], capture_output=True)
    else: r = subprocess.run([family, 'rule', t, '--policy', tmp], capture_output=True)
    got = open(tmp, 'rb').read() if r.returncode == 0 else None
    if r.returncode not in (0, 2) or (r.returncode == 2 and not r.stderr.startswith(b'family: ')) or b'mistake' in r.stderr: print('BROKEN', repr(t), r); different += 1; continue
    if (want is None) != (got is None): print('DIFFERENT', repr(t), want, r); different += 1; continue
    if want is None: tally['refused by both'] += 1; continue
    kind, a = want
    if kind == 'at most':
        if got != b'SP01' + a.to_bytes(4, 'little'): print('DIFFERENT', repr(t), want, got); different += 1
        tally['at most'] += 1; continue
    rows = machine(got)
    few = sorted(set(a)) + [0, 32, 255]
    for d in [bytes(range(256)), bytes(b for x in range(256) for b in (x, few[0]))] + [bytes(R.choice(few) if R.random() < .9 else R.randrange(256) for _ in range(R.randrange(40))) for _ in range(40)] + [bytes(a), bytes(a) * 3]:
        if runs(rows, d) != count(kind, a, d): print('DIFFERENT', repr(t), d, runs(rows, d), count(kind, a, d)); different += 1; break
    tally[kind] += 1
print(sum(tally.values()), 'rules,', different, 'different.', dict(tally))
sys.exit(different > 0)
