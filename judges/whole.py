#!/usr/bin/python3
"""The whole command against the originals, the GNU tools and this processor.
   python3 -I judges/whole.py FAMILY SEED N SPOILED      N rules, and for each so many copies of its code with something changed"""
import random, re, subprocess, sys, os, collections, ctypes, mmap
here = os.path.dirname(os.path.abspath(__file__))
family, seed = os.path.abspath(sys.argv[1]), int(sys.argv[2])
work = f"/home/claude/agents/join/work/whole-{seed}"
os.makedirs(work, exist_ok=True)
os.chdir(work)
# rules, the second reader and counting by the meaning come from rules.py
src = open(here + '/rules.py').read().split("tally = collections.Counter()")[0]
argv, sys.argv = sys.argv, ['', family, str(seed), '0']
exec(src)
sys.argv = argv
n, copies = int(argv[3]), int(argv[4])
SPL = '/home/claude/now/Splendida/target/release/'
EF = '/home/claude/now/Emperor/languages/x86-64/fold/target/release/emperor-fold'
CANARY = os.environ.get('CANARY_COMMAND', '/home/claude/agents/join/work/canary-alone')
CHECK = '/home/claude/agents/join/work/emperor-check'
if not os.path.exists(CHECK): subprocess.run(['rustc', '--edition', '2021', '-O', '-o', CHECK, '/home/claude/now/Emperor/languages/x86-64/check.rs'], check=True)
subprocess.run(['gcc', '-O2', '-shared', '-fPIC', '-o', 'native.so', here + '/native.c'], check=True)
N = ctypes.CDLL('./native.so')
N.call_fold.restype = ctypes.c_uint64
N.call_fold.argtypes = [ctypes.c_void_p, ctypes.c_char_p, ctypes.c_uint32, ctypes.c_uint8]
N.call_bound.restype = ctypes.c_uint32
N.call_bound.argtypes = [ctypes.c_void_p, ctypes.c_uint32]
N.first_wrong.argtypes = [ctypes.c_void_p, ctypes.c_char_p, ctypes.c_char_p, ctypes.c_int, ctypes.c_char_p]
page = mmap.mmap(-1, 4096, prot=mmap.PROT_READ | mmap.PROT_WRITE | mmap.PROT_EXEC)
place = ctypes.addressof(ctypes.c_char.from_buffer(page))
def run(*a, stdin=None): return subprocess.run(a, input=stdin, capture_output=True)
tally = collections.Counter()
bad = 0
def wrong(*a):
    global bad
    bad += 1
    print('DIFFERENT', *a)
def answer(out, who):
    m = re.search(rb'(?m)^' + who + rb' .*\n((?: {11}.*\n)+)', out)
    return m[1].decode() if m else ''

def ask_originals(kind, policy, code):
    """what the programs of Emperor and Splendida in Rust say: known, right, evidence, words"""
    if kind == 'at most':
        k = int.from_bytes(policy[4:], 'little')
        e = run(CHECK, str(k), stdin=code).returncode
        s = run(SPL + 'splendida', stdin=policy + code)
        if (e == 0) != (s.returncode == 0): wrong('the originals differ', policy, code.hex())
        return s.returncode != 2, {0: 0, 1: 1, 2: 2}[s.returncode], s.stdout, ''
    e = run(EF, 'check', 'sysv', stdin=code)
    open('o.ft01', 'wb').write(policy); open('o.bin', 'wb').write(code)
    s = run(SPL + 'splendida-fold', 'prove', 'sysv', 'o.ft01', 'o.bin')
    return e.returncode == 0, {0: 0, 1: 1, 2: 2}[s.returncode], s.stdout, s.stderr.decode()

def judge(rule, kind, a, policy, code, made):
    for f in ('f.o', 'f.proof', 'f.h', 'f.bin'):
        if os.path.exists(f): os.remove(f)
    if made: r = run(family, 'make', rule, '--name', 'f', '-o', 'f.o', '--proof', 'f.proof', '--code', 'f.bin', '--header', 'f.h')
    else:
        open('c.bin', 'wb').write(code)
        r = run(family, 'check', rule, 'c.bin', '--name', 'f', '-o', 'f.o', '--proof', 'f.proof', '--code', 'f.bin', '--header', 'f.h')
    out = r.stdout
    if made:
        if r.returncode == 2 and b'\ncode       none' in out: tally['no way known to write it'] += 1; return None
        if r.returncode: wrong('made and not accepted', rule, out.decode(), r.stderr); return None
        code = open('f.bin', 'rb').read()
    if b'mistake' in r.stderr or r.stderr: wrong('trouble', rule, code.hex(), r.stderr); return code
    E, S, C, H = (answer(out, w) for w in (b'Emperor', b'Splendida', b'Canary', b'Humboldt'))
    if not (E and S and C and H): wrong('an answer is missing', rule, code.hex(), out); return code
    known, right, proof, words = ask_originals(kind, policy, code)
    # Emperor. The command also names functions for Windows, which these programs are not asked about
    e = 'no function Emperor knows' not in E and 'Windows' not in E
    if e != known: wrong('Emperor', rule, code.hex(), E, known)
    s = 0 if S.lstrip().startswith('yes') else 1 if S.lstrip().startswith('no.') else 2
    if s != right: wrong('Splendida', rule, code.hex(), S, right, words)
    # Canary, against its own command on the same contract
    t = b'fn f(x: u32) -> u32 gives result <= 1' if kind == 'at most' else b'fn f(p: read u8[n], n: u32, s: u8) -> u64'
    if kind == 'at most':
        k = int.from_bytes(policy[4:], 'little')
        t = b'fn f(x: u32) -> u32 gives result == 1' if k == 2**32 - 1 else b'fn f(x: u32) -> u32 gives result <= 1, %d*result + x >= %d, %d*result + x <= 4294967295' % (k + 1, k + 1, 2**32 - 1 - k)
    open('c.txt', 'wb').write(t + b'\n on x86-64 ' + code.hex().encode() + b'\n')
    q = run(CANARY, 'make', 'c.txt')
    c = 0 if C.lstrip().startswith('yes') else 1 if C.lstrip().startswith('no') and not C.lstrip().startswith('not') else 2
    want = 1 if q.returncode or b'may never end' in q.stdout else 0
    if c != want and not (c == 2 and 'can never run' in C): wrong('Canary', rule, code.hex(), C, q.stdout, q.stderr)
    tally[('made' if made else 'changed') + ': Emperor ' + 'yes'*e + 'does not know it'*(not e) + ', Splendida ' + ['yes', 'no', 'not answered'][s] + ', Canary ' + ['yes', 'no', 'not answered'][c]] += 1
    status = 1 if 1 in (s, c) else 2 if 2 in (s, c) or not e and 'Windows' not in E else 0
    if r.returncode != status: wrong('status', rule, code.hex(), r.returncode, status)
    if (status == 0) != os.path.exists('f.o'): wrong('object file', rule, code.hex())
    if status == 0:
        if open('f.proof', 'rb').read() != proof: wrong('evidence', rule, code.hex(), proof)
        if open('f.bin', 'rb').read() != code: wrong('plain bytes', rule, code.hex())
        # GNU's tools on the object file
        run('objcopy', '-O', 'binary', '--only-section=.text', 'f.o', 'f.text')
        if open('f.text', 'rb').read() != code: wrong('code in the object file', rule, code.hex())
        names = run('nm', 'f.o').stdout.split()
        if names != [b'0' * 16, b'T', b'f'] or b'no relocations' not in run('readelf', '-r', 'f.o').stdout: wrong('names in the object file', rule, names)
    # On the processor. Only what Emperor's original accepted runs here
    if not known: return code
    page.seek(0); page.write(code + b'\xcc' * 16)
    if kind == 'at most':
        k = int.from_bytes(policy[4:], 'little')
        xs = {0, 1, 2**32 - 1, k, max(k - 1, 0), min(k + 1, 2**32 - 1)} | {R.randrange(2**32) for _ in range(20)}
        if s == 0:
            for x in xs:
                if N.call_bound(place, x) != (x <= k): wrong('the processor', rule, code.hex(), x)
        elif s == 1:
            m = re.search(r'differ is (\d+): this gives (\d) and the rule says (\d)', S)
            x, is_, should = map(int, m.groups())
            if proof != x.to_bytes(4, 'little') + bytes([is_, should]): wrong('evidence', rule, code.hex(), S, proof)
            if N.call_bound(place, x) != is_ or should != (x <= k) or is_ == should: wrong('the processor', rule, code.hex(), S)
            for y in xs | {max(x - 1, 0)}:
                if y < x and N.call_bound(place, y) != (y <= k): wrong('not the least', rule, code.hex(), y)
        return code
    rows = machine(policy)
    nexts = bytes(x[0] for row in rows for x in row); events = bytes(x[1] for row in rows for x in row)
    o = ctypes.create_string_buffer(8)
    if s == 0:
        states = proof[6:]
        few = sorted(set(a)) + [0, 32, 255]
        for _ in range(60):
            d = bytes(R.choice(few) if R.random() < .9 else R.randrange(256) for _ in range(R.randrange(60)))
            cut = R.randrange(len(d) + 1)
            x = N.call_fold(place, d, len(d), 0)
            y = N.call_fold(place, d[:cut], cut, 0)
            z = N.call_fold(place, d[cut:], len(d) - cut, y >> 32)
            q = 0
            for b in d: q = rows[q][b][0]
            if x >> 40 or x & 0xffffffff != count(kind, a, d) or x >> 32 != states[q] or z >> 32 != x >> 32 or (y + z) & 0xffffffff != x & 0xffffffff: wrong('the processor', rule, code.hex(), d, hex(x)); break
        if N.first_wrong(place, nexts, events, 2, o) != -1: wrong('the processor', rule, code.hex(), o.raw)
    elif s == 1:
        # the same state and byte as the original
        m = re.search(r'state (\d+), byte ([0-9a-f]{2})', S)
        w = re.search(r'state: (\d+), byte: (\d+)', words)
        if (int(m[1]), int(m[2], 16)) != (int(w[1]), int(w[2])): wrong('state and byte', rule, code.hex(), S, words)
        most = 2
        m = re.search(r'counts wrong: ([0-9a-f ]+)\. It gives (\d+) and the rule says (\d+)', S)
        if m:
            d = bytes.fromhex(m[1])
            tally[f'shortest wrong input has {len(d)} bytes'] += 1
            if N.call_fold(place, d, len(d), 0) & 0xffffffff != int(m[2]) or count(kind, a, d) != int(m[3]) or m[2] == m[3]: wrong('the wrong input', rule, code.hex(), S)
            if len(d) == 3 and R.random() < .2: most = 3
            l = N.first_wrong(place, nexts, events, most, o)
            if l != (len(d) if len(d) <= most else -1) or l > 0 and o.raw[:l] != d: wrong('not the least input', rule, code.hex(), S, o.raw[:max(l, 0)])
        elif 'counts every input right' in S:
            tally['counts right, but its states differ'] += 1
            if N.first_wrong(place, nexts, events, 2, o) != -1: wrong('it does count wrong', rule, code.hex(), o.raw)
        else: tally['long wrong input'] += 1
    return code

def pieces(body):
    at = 0
    while at < len(body):
        k = 3
        if body[at] == 0x41 and body[at + 1] == 0x80: k = 4
        if body[at + 1] == 0x39 or k == 4 and body[at + 2] >> 3 & 7 == 7: k += 4
        yield bytes(body[at:at + k]); at += k
def bent(code):
    """another body in the same frame, most of the time one that Emperor still knows"""
    r = [bytearray(x) for x in pieces(code[24:-16])]
    j = R.randrange(len(r)); x = r[j]
    w = R.randrange(9)
    if w < 4 and x[0] == 0x41 and x[1] == 0x80: x[3] = R.choice([R.randrange(256), x[3] + 1 & 255, x[3] ^ 1, 0, 1, 255])
    elif w < 5 and len(x) > 6: x[-2] = 0x92 + R.randrange(6)
    elif w < 6: x[2] = x[2] & 0xf8 | R.choice([0, 2, 3])
    elif w < 7 and x[0] == 0x45 and x[1] != 0x39: x[1] = R.choice([0x89, 0x21, 0x09, 0x31])
    elif w == 7 and len(r) > 2: del r[j]
    elif j: r[j], r[j - 1] = r[j - 1], r[j]
    b = b''.join(r)
    if not 6 <= len(b) <= 114: return code
    return code[:18] + bytes([len(b) + 13]) + code[19:24] + b + code[-16:-9] + bytes([243 - len(b)]) + code[-8:]

for i in range(n):
    rule_ = rule()
    want = read(rule_.encode())
    if want is None or rule_.startswith('-'): continue
    kind, a = want
    if os.path.exists('p'): os.remove('p')
    if run(family, 'rule', rule_, '--policy', 'p').returncode: wrong('rule', rule_); continue
    policy = open('p', 'rb').read()
    code = judge(rule_, kind, a, policy, None, True)
    if code is None: continue
    for _ in range(copies):
        c = bytearray(code)
        # mostly in the part that calculates
        lo, hi = (0, len(c)) if kind == 'at most' or R.random() < .2 else (24, len(c) - 16)
        for _ in range(R.choice([1, 1, 1, 2])):
            j = R.randrange(lo, hi)
            c[j] = R.choice([R.randrange(256), c[j] ^ 1 << R.randrange(8), 0x92 + R.randrange(6) if 0x92 <= c[j] <= 0x97 else c[j] + 1 & 255])
        if kind != 'at most' and R.random() < .7: c = bent(code)
        if bytes(c) != code: judge(rule_, kind, a, policy, bytes(c), False)
print(bad, 'different')
for k, v in sorted(tally.items(), key=lambda x: str(x[0])): print(f'  {k}: {v}')
sys.exit(bad > 0)
