#!/usr/bin/python3
"""Is the contract that Canary is asked for the tightest of its kind? For each kind of rule: the contract itself has to be
accepted, and each one that promises more has to be refused.   python3 -I judges/contracts.py FAMILY CANARY"""
import subprocess, sys, os
family, canary = map(os.path.abspath, sys.argv[1:3])
w = '/home/claude/agents/join/work/contracts'; os.makedirs(w, exist_ok=True); os.chdir(w)
def asks(t):
    open('t.txt', 'w').write(t)
    r = subprocess.run([canary, 'make', 't.txt'], capture_output=True)
    return 'yes' if r.returncode == 0 and b'may never end' not in r.stdout else 'no'
bad = shown = 0
def expect(want, t):
    global bad
    g = asks(t)
    if g != want: bad += 1; print('DIFFERENT', want, g, t)
rules = ["byte 10", "range 'a' 'z'", "mask 0x80 0x80", "mask! 0xC0 0x80", r"pair '\r' '\n'", "pair 65 65", "triple '-' '-' '>'", "triple 'a' 'b' 'c'", r"abab '\r' '\n'", "edge 33 126", "span '[' ']'", "span 34 34", "escape 92 34"]
for r in rules:
    subprocess.run([family, 'make', r, '--code', 'c.bin'], check=True, capture_output=True)
    c = '\n    on x86-64 ' + open('c.bin', 'rb').read().hex() + '\n'
    expect('yes', 'fn f(p: read u8[n], n: u32, s: u8) -> u64' + c)
    expect('no', 'fn f(p: read u8[n - 1], n: u32, s: u8) -> u64 needs n >= 1' + c)   # it reads the last byte too
    expect('no', 'fn f(p: read u8[n], m: u32, n: u32, s: u8) -> u64' + c)            # and goes by the second input, not another
    expect('no', 'fn f(p: read u8[n], n: u32, s: u8) -> u64 gives result <= n' + c)  # this is not true: the state stands above the count
    shown += asks('fn f(p: read u8[n], n: u32, s: u8) -> u64 gives result <= 1099511627775' + c) == 'yes'   # true, but is it shown?
for n in [0, 1, 126, 127, 128, 7812500, 2**31, 2**32 - 130, 2**32 - 129, 2**32 - 2, 2**32 - 1]:
    subprocess.run([family, 'make', f'x: u32 <= {n}', '--code', 'c.bin'], check=True, capture_output=True)
    c = '\n    on x86-64 ' + open('c.bin', 'rb').read().hex() + '\n'
    def exact(k): return 'fn f(x: u32) -> u32 gives result == 1' + c if k == 2**32 - 1 else f'fn f(x: u32) -> u32 gives result <= 1, {k + 1}*result + x >= {k + 1}, {2**32 - 1 - k}*result + x <= 4294967295' + c
    for k in [k for k in (n - 1, n, n + 1) if 0 <= k < 2**32]: expect('yes' if k == n else 'no', exact(k))
print(len(rules), 'machines and 11 thresholds,', bad, 'answers not as expected. The result below 2^40 is shown for', shown, 'of the machines')
