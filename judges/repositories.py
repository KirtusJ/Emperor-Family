#!/usr/bin/python3
"""Cases out of the files that Emperor and Splendida ship: every piece of machine code, with every table, for both conventions.
   python3 -I judges/repositories.py > cases     then judges/compare.sh file NAME"""
import os, sys
codes, tables, certificates = {}, {}, {}
for top in ('/home/claude/now/Emperor', '/home/claude/now/Splendida'):
    for d, _, fs in os.walk(top):
        if '/target' in d or '/.git' in d: continue
        for f in fs:
            p = os.path.join(d, f)
            if os.path.getsize(p) > 200000: continue
            b = open(p, 'rb').read()
            if f.endswith('.bin') or f.endswith('.ef01'): codes[b] = p
            if b[:4] == b'FT01': tables[b] = p
            if b[:4] == b'SF01': certificates[b] = p
def record(kind, way, *fields): sys.stdout.buffer.write(kind + bytes([way]) + b''.join(len(f).to_bytes(4, 'little') + f for f in fields))
for c in codes:
    for way in (1, 2):
        record(b'E', way, c)
        for l in (0, 10, 127, 7812500, 2**32 - 1): record(b'T', way, l.to_bytes(4, 'little'), c)
        for t in tables: record(b'S', way, c, t)
for t in tables: record(b'F', 1, t)
# certificates only where a frame can fit
for c in codes:
    if c[:4] not in (b'\x48\x89\xf9\x44', b'\x45\x0f\xb6\xd0'): continue
    way = 1 if c[0] == 0x48 else 2
    for t in tables:
        record(b'M', way, c, t)
        for p in certificates:
            if p[5:6] == t[4:5]: record(b'C', way, c, t, p)
print(len(codes), 'pieces of code,', len(tables), 'tables,', len(certificates), 'certificates', file=sys.stderr)
