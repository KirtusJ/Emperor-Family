#!/usr/bin/python3
"""Do the programs inside the command really go through Humboldt's receiver, and what happens if one is damaged?
Changes the machine code of one program in the archive, builds the command from that, and runs it.
   python3 -I judges/tamper.py ARCHIVE SEED N"""
import random, subprocess, sys, os, collections
archive, R, n = open(sys.argv[1], 'rb').read(), random.Random(int(sys.argv[2])), int(sys.argv[3])
H = '/home/claude/now/Humboldt/'
w = '/home/claude/agents/join/work/tamper'; os.makedirs(w, exist_ok=True); os.chdir(w)
at, parts = 4, []
while at < len(archive): k = int.from_bytes(archive[at:at + 4], 'little'); parts.append(bytearray(archive[at + 4:at + 4 + k])); at += 4 + k
names = {4: 'rule', 6: 'maker', 8: 'what', 10: 'right', 12: 'rows', 14: 'scout', 16: 'check', 18: 'show', 20: 'object'}
def run(ps):
    o = archive[:4] + b''.join(len(p).to_bytes(4, 'little') + p for p in ps)
    open('archive', 'wb').write(o)
    subprocess.run([H + 'humboldt', 'run', H + 'src/build.hb', 'archive', '--read', H + 'src', '--allow', 'programs', '--output', 'family', '--executable'], check=True, capture_output=True)
    if os.path.exists('t.o'): os.remove('t.o')
    r = subprocess.run(['./family', 'make', 'pair 1 2', '-o', 't.o'], capture_output=True, timeout=300)
    return r, open('t.o', 'rb').read() if os.path.exists('t.o') else None
def text(o):
    open('x.o', 'wb').write(o)
    if subprocess.run(['objcopy', '-O', 'binary', '--only-section=.text', 'x.o', 'x.text'], capture_output=True).returncode: return 'no object file'
    return open('x.text', 'rb').read(), subprocess.run(['nm', 'x.o'], capture_output=True).stdout
def boundary(code, at):
    """the first instruction from `at` on, by GNU's disassembler"""
    open('x.bin', 'wb').write(code)
    d = subprocess.run(['objdump', '-D', '-b', 'binary', '-m', 'i386:x86-64', 'x.bin'], capture_output=True, text=True).stdout
    return min(int(l.split(':')[0], 16) for l in d.splitlines() if ':\t' in l and int(l.split(':')[0], 16) >= at)
good, obj = run(parts)
assert good.returncode == 0 and obj
tally = collections.Counter()
bad = 0
def ask(k, ps, what):
    global bad
    r, o = run(ps)
    if r.returncode == 0: res = 'same answers, same file' if (r.stdout, o) == (good.stdout, obj) else 'other words, same file' if o == obj else 'another file with the same code and name' if text(o) == text(obj) else 'OTHER CODE'
    else: res = 'no file, status ' + str(r.returncode)
    if r.returncode not in (0, 1, 2) or r.returncode and o or res == 'OTHER CODE': bad += 1; print('BAD', what, names[k], r)
    tally[what, res] += 1
for k in names:
    # a call of the operating system in the place of an instruction: the first, and one in the middle
    for at in (0, boundary(parts[k], len(parts[k]) // 2)):
        ps = [bytearray(p) for p in parts]; ps[k][at:at + 2] = b'\x0f\x05'
        ask(k, ps, 'system call put in')
for _ in range(n):
    k = R.choice(list(names)); ps = [bytearray(p) for p in parts]
    i = R.randrange(len(ps[k])); ps[k][i] ^= 1 << R.randrange(8)
    ask(k, ps, 'one bit changed')
for k, v in sorted(tally.items()): print(' ', *k, v)
sys.exit(bad > 0)
