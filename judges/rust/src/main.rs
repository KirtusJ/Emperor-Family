//! The judge's side in Rust: makes cases, and answers them with the originals of Emperor and Splendida.
//!   judge cases KIND SEED N > cases       KIND: threshold mutants bodies proofs tables certificates
//!   judge answers < cases > answers
//! judges/batch.txt answers the same cases with emperor.txt and splendida.txt. Then the two files are compared.
use std::io::{self, Read, Write};
#[allow(dead_code)]
mod recognize { include!(concat!(env!("OUT_DIR"), "/recognize.rs")); }
#[allow(dead_code)]
mod check { include!(concat!(env!("OUT_DIR"), "/check.rs")); }
use emperor_fold as ef;
use splendida::fold as sf;

pub struct Rng(pub u64);
impl Rng {
    fn next(&mut self) -> u64 { self.0 ^= self.0 << 13; self.0 ^= self.0 >> 7; self.0 ^= self.0 << 17; self.0.wrapping_mul(0x2545F4914F6CDD1D) >> 16 }
    fn below(&mut self, n: usize) -> usize { (self.next() % n as u64) as usize }
    fn chance(&mut self, n: usize) -> bool { self.below(n) == 0 }
    fn byte(&mut self) -> u8 { self.next() as u8 }
    fn odd_byte(&mut self) -> u8 { match self.below(4) { 0 => [0, 1, 2, 127, 128, 129, 254, 255][self.below(8)], _ => self.byte() } }
}

// ---- a record: its kind, then each field with two (or four) bytes of length
fn field(o: &mut Vec<u8>, b: &[u8]) { o.extend((b.len() as u32).to_le_bytes()); o.extend(b); }
fn record(kind: u8, way: u8, fields: &[&[u8]]) {
    let mut o = vec![kind, way];
    for f in fields { field(&mut o, f); }
    io::stdout().lock().write_all(&o).unwrap();
}

fn abi_r(w: u8) -> recognize::Abi { if w == 1 { recognize::Abi::SystemV } else { recognize::Abi::Win64 } }
fn abi_t(w: u8) -> splendida::threshold::Abi { if w == 1 { splendida::threshold::Abi::SystemV } else { splendida::threshold::Abi::Win64 } }
fn abi_e(w: u8) -> ef::Abi { if w == 1 { ef::Abi::SystemV } else { ef::Abi::Windows } }
fn abi_s(w: u8) -> sf::Abi { if w == 1 { sf::Abi::SystemV } else { sf::Abi::Windows } }

// ---- what the originals say, written as the library writes it
// How far a function agrees with any that the profile knows: the originals do not say it, so this goes by the shapes
fn place(code: &[u8]) -> u8 {
    let mut best = 0;
    for way in 1..=2 { for kind in 0..3 { for wide in [false, true] {
        let s = spelled(way, kind, wide, 0);
        let at = if kind < 2 { 4 } else { 2 };
        let free = at..at + if wide { 4 } else { 1 };
        best = best.max((0..s.len().min(code.len())).take_while(|i| free.contains(i) || s[*i] == code[*i]).count());
    } } }
    best as u8
}
fn threshold(way: u8, limit: u32, code: &[u8], o: &mut Vec<u8>) {
    // Emperor, both conventions: which function
    match recognize::decoded(code) {
        None => o.extend([0, place(code)]),
        Some((a, c)) => { o.push(if a == recognize::Abi::SystemV { 1 } else { 2 }); o.extend(c.to_le_bytes()) }
    }
    // Emperor, the older receiver, System V only
    match check::classified(code) { None => o.push(0), Some(c) => { o.push(1); o.extend(c.to_le_bytes()) } }
    // Splendida's rule, and Emperor's verdict of the same shape
    let mut a = vec![];
    use splendida::threshold::Failure as F;
    match splendida::threshold::prove(abi_t(way), limit, code) {
        Ok(_) => a.push(0),
        Err(F::Outside) => a.push(2),
        Err(F::WrongConvention { found }) => a.extend([3, if found == splendida::threshold::Abi::SystemV { 1 } else { 2 }]),
        Err(F::Mismatch { x, actual, expected }) => { a.push(1); a.extend(x.to_le_bytes()); a.extend([actual as u8, expected as u8]) }
    }
    let mut b = vec![];
    match recognize::check(abi_r(way), limit, code) {
        recognize::Verdict::Accepted => b.push(0),
        recognize::Verdict::Outside => b.push(2),
        recognize::Verdict::WrongConvention { found } => b.extend([3, if found == recognize::Abi::SystemV { 1 } else { 2 }]),
        recognize::Verdict::Mismatch { x, actual, expected } => { b.push(1); b.extend(x.to_le_bytes()); b.extend([actual as u8, expected as u8]) }
    }
    assert_eq!(a, b, "Emperor and Splendida differ among themselves");
    assert_eq!(check::matches(code, limit), way == 1 && a == [0] || way == 2 && recognize::check(recognize::Abi::SystemV, limit, code) == recognize::Verdict::Accepted);
    o.extend(a);
    // The command `splendida` on the request SP01
    let mut r = b"SP01".to_vec();
    r.extend(limit.to_le_bytes());
    r.extend(code);
    match splendida::sp01::review(&r) {
        Ok(_) => { o.push(0); o.extend(&r) }
        Err(splendida::sp01::Failure::Outside) => o.push(2),
        Err(splendida::sp01::Failure::Mismatch { x, actual, expected }) => { o.push(1); o.extend(x.to_le_bytes()); o.extend([actual as u8, expected as u8]) }
    }
}
fn lane(l: ef::Lane) -> u8 { match l { ef::Lane::Input => 1, ef::Lane::State => 2, ef::Lane::Scratch => 3 } }
fn reason(r: ef::Reason) -> (u8, u8) {
    use ef::Reason::*;
    match r { Length => (1, 0), Entry => (2, 0), Control => (3, 0), Displacement => (4, 0), Exit => (5, 0), Instruction => (6, 0), Condition => (7, 0),
        Uninitialized(l) => (8, lane(l)), ExpectedBit(l) => (9, lane(l)), SecondEmission => (10, 0), MissingEmission => (11, 0) }
}
// The table of an accepted function from state 0 on, and a number made of all 65,536 steps
fn table_of(t: &ef::Typed) -> (Vec<u8>, Vec<u8>) {
    let mut stored = vec![0u8];
    let mut number = [None; 256];
    number[0] = Some(0u8);
    let mut o = b"FT01\0".to_vec();
    let mut i = 0;
    while i < stored.len() {
        let mut said = None;
        for b in 0..=255u8 {
            let (s, e) = t.step(stored[i], b);
            let k = *number[s as usize].get_or_insert_with(|| { stored.push(s); (stored.len() - 1) as u8 });
            if said == Some((k, e)) { let n = o.len(); o[n - 3] = b } else { o.extend([b, k, e as u8]); said = Some((k, e)) }
        }
        i += 1;
    }
    o[4] = (stored.len() - 1) as u8;
    (o, stored)
}
fn digest(h: u32, x: u32) -> u32 { (h ^ x).wrapping_mul(0x01000193) }
fn body(way: u8, code: &[u8], o: &mut Vec<u8>) {
    match ef::check(abi_e(way), code) {
        Err(e) => { let (r, l) = reason(e.reason); o.extend([r, l, e.offset as u8, 0]) }
        Ok(t) => {
            o.extend([0; 4]);
            let (f, s) = table_of(&t);
            field(o, &f);
            field(o, &s);
            let mut h = 0u32;
            for s in 0..=255u8 { for b in 0..=255u8 { let (n, e) = t.step(s, b); h = digest(h, n as u32 | (e as u32) << 8) } }
            o.extend(h.to_le_bytes());
        }
    }
}
fn fold_error(e: sf::Error) -> Vec<u8> {
    use sf::Error::*;
    match e {
        Table => vec![1], Code => vec![2], Certificate => vec![3],
        Step { state, byte, expected, actual } => vec![4, state, byte, expected.next, expected.event as u8, actual.next, actual.event as u8],
        Collision { state, byte, next, representative } => vec![5, state, byte, next, representative],
        Unreached(s) => vec![6, s],
        Event { state, byte, expected, actual } => vec![7, state, byte, expected as u8, actual as u8],
    }
}
// The first input counted wrong, by carrying whole words along: nothing but the originals' single steps is used
fn miscounted(way: u8, code: &[u8], table: &[u8], o: &mut Vec<u8>) {
    let (Ok(c), Ok(t)) = (ef::check(abi_e(way), code), sf::Table::parse(table)) else { o.push(0); return };
    o.push(1);
    let mut seen = std::collections::HashSet::from([(0u8, 0u8)]);
    let mut q = std::collections::VecDeque::from([(0u8, 0u8, vec![], 0u32)]);
    while let Some((s, r, w, n)) = q.pop_front() {
        for b in 0..=255u8 {
            let a = t.step(s, b).unwrap();
            let (r2, e) = c.step(r, b);
            let mut v = w.clone();
            v.push(b);
            if e != a.event { o.extend((n + a.event as u32).to_le_bytes()); o.extend(v); return }
            if seen.insert((a.next, r2)) { q.push_back((a.next, r2, v, n + e as u32)) }
        }
    }
}
fn answers() {
    let mut d = vec![];
    io::stdin().read_to_end(&mut d).unwrap();
    let mut at = 0;
    let mut o = vec![];
    let mut out = io::stdout().lock();
    let mut n = 0u64;
    let mut tally = std::collections::BTreeMap::<String, u64>::new();
    while at < d.len() {
        let (kind, way) = (d[at], d[at + 1]);
        at += 2;
        let at0 = at;
        let mut next = || { let n = u32::from_le_bytes(d[at..at + 4].try_into().unwrap()) as usize; at += 4 + n; &d[at - n..at] };
        o.clear();
        let what;
        match kind {
            b'T' => { let l = u32::from_le_bytes(next().try_into().unwrap()); let c = next(); threshold(way, l, c, &mut o); let k = o.iter().position(|_| true).map(|_| splendida::threshold::prove(abi_t(way), l, c).map(|_| ()).map_err(|e| format!("{e:?}").split([' ', '{']).next().unwrap().to_string())).unwrap(); what = format!("{k:?}") }
            b'R' => {
                match splendida::sp01::review(next()) {
                    Ok(_) => { o.push(0); o.extend(&d[at - u32::from_le_bytes(d[at0..at0 + 4].try_into().unwrap()) as usize..at]) }
                    Err(splendida::sp01::Failure::Outside) => o.push(2),
                    Err(splendida::sp01::Failure::Mismatch { x, actual, expected }) => { o.push(1); o.extend(x.to_le_bytes()); o.extend([actual as u8, expected as u8]) }
                }
                what = ["yes", "no", "outside"][o[0] as usize].into()
            }
            b'E' => { body(way, next(), &mut o); what = if o[0] == 0 { "accepted".into() } else { format!("refused, reason {}", o[0]) } }
            b'A' => { match ef::check(abi_e(way), next()) { Ok(_) => o.extend([0; 4]), Err(e) => { let (r, l) = reason(e.reason); o.extend([r, l, e.offset as u8, 0]) } } what = if o[0] == 0 { "accepted".into() } else { format!("refused, reason {}", o[0]) } }
            b'S' => { let c = next(); let t = next(); match sf::prove(abi_s(way), c, t) { Ok(p) => o.extend(p.as_bytes()), Err(e) => o.extend(fold_error(e)) } what = if o[0] == b'S' { "certificate".into() } else { format!("answer {}", o[0]) } }
            b'M' => { let c = next(); let t = next(); miscounted(way, c, t, &mut o); what = match o.len() { 1 if o[0] == 0 => "no code or no table".into(), 1 => "counts everything right".into(), n => format!("wrong first after {} bytes", match n - 5 { 1..=4 => (n - 5).to_string(), 5..=9 => "5 to 9".into(), _ => "10 and more".into() }) } }
            b'C' => { let c = next(); let t = next(); let p = next(); match sf::check(abi_s(way), c, t, p) { Ok(_) => {} Err(e) => o.extend(fold_error(e)) } what = if o.is_empty() { "agrees".into() } else { format!("answer {}", o[0]) } }
            b'F' => {
                let t = next();
                match sf::Table::parse(t) {
                    Err(_) => o.push(0),
                    Ok(p) => { o.push(1); let mut h = 0; for s in 0..p.states() { for x in p.row(s as u8).unwrap() { h = digest(h, x.next as u32 | (x.event as u32) << 8) } } o.extend(h.to_le_bytes()) }
                }
                what = if o[0] == 1 { "table".into() } else { "no table".into() }
            }
            _ => panic!("no such record"),
        }
        let mut f = vec![];
        field(&mut f, &o);
        out.write_all(&f).unwrap();
        n += 1;
        *tally.entry(format!("{} {}", kind as char, what)).or_default() += 1;
    }
    eprintln!("{n} answers");
    for (k, v) in tally { eprintln!("  {k}: {v}") }
}

// ---- cases
const COMPARE: [[u8; 2]; 2] = [[0x83, 0xff], [0x83, 0xf9]];
fn spelled(way: u8, kind: usize, wide: bool, n: u32) -> Vec<u8> {
    let mut o = vec![];
    if kind < 2 { o.extend([0x31, 0xc0]) }
    o.push(if wide { 0x81 } else { 0x83 });
    o.push(COMPARE[way as usize - 1][1]);
    o.extend(&n.to_le_bytes()[..if wide { 4 } else { 1 }]);
    o.extend::<&[u8]>(match kind { 0 => &[0x0f, 0x92, 0xc0, 0xc3], 1 => &[0x0f, 0x96, 0xc0, 0xc3], _ => &[0x19, 0xc0, 0xf7, 0xd8, 0xc3] });
    o
}
const LIMITS: [u32; 18] = [0, 1, 10, 25, 126, 127, 128, 129, 255, 256, 7812500, 0x7fffffff, 0x80000000, 0xffffff7e, 0xffffff7f, 0xffffff80, u32::MAX - 1, u32::MAX];
fn threshold_cases(r: &mut Rng, n: usize) {
    let t = |way: u8, l: u32, c: &[u8]| record(b'T', way, &[&l.to_le_bytes(), c]);
    // every spelling at every edge, asked for all edges and both conventions
    for way in 1..=2 { for kind in 0..3 { for wide in [false, true] { for c in LIMITS { for l in LIMITS { for asked in 1..=2 { t(asked, l, &spelled(way, kind, wide, c)) } } } } } }
    // every change of one byte, every length, every byte behind it
    for way in 1..=2 { for kind in 0..3 { for wide in [false, true] { for c in [10u32, 127, 7812501, 0xffffff80] {
        let code = spelled(way, kind, wide, c);
        let l = if kind == 1 { c } else { c.wrapping_sub(1) };
        for i in 0..code.len() { for v in 0..=255 { let mut m = code.clone(); m[i] = v; t(way, l, &m) } }
        for k in 0..code.len() { t(way, l, &code[..k]) }
        for v in 0..=255 { let mut m = code.clone(); m.push(v); t(way, l, &m) }
    } } } }
    for _ in 0..n {
        let wide = r.chance(2);
        let c = if r.chance(3) { LIMITS[r.below(18)] } else { r.next() as u32 >> r.below(32) };
        let way = 1 + r.below(2) as u8;
        let mut code = spelled(way, r.below(3), wide, c);
        for _ in 0..[0, 0, 1, 2, 3][r.below(5)] { let i = r.below(code.len()); code[i] = r.odd_byte() }
        if r.chance(20) { let i = r.below(code.len() + 1); code.insert(i, r.byte()) }
        if r.chance(20) { let i = r.below(code.len()); code.remove(i); }
        if r.chance(50) { code = (0..r.below(16)).map(|_| r.byte()).collect() }
        let l = match r.below(4) { 0 => c, 1 => c.wrapping_sub(1), 2 => c.wrapping_add(1), _ => r.next() as u32 };
        t(if r.chance(10) { 3 - way } else { way }, l, &code);
        // the same as a request, with its head perhaps not in order
        if r.chance(3) {
            let mut q = [b"SP01", &l.to_le_bytes()[..], &code].concat();
            if r.chance(3) { let i = r.below(8); q[i] = r.odd_byte() }
            if r.chance(5) { q.truncate(r.below(14).min(q.len())) }
            record(b'R', 1, &[&q]);
        }
    }
}
fn framed(way: u8, body: &[u8]) -> Vec<u8> {
    let mut o = if way == 1 { vec![0x48, 0x89, 0xf9, 0x44, 0x0f, 0xb6, 0xd2, 0x89, 0xf2] } else { vec![0x45, 0x0f, 0xb6, 0xd0] };
    o.extend([0x31, 0xc0, 0x45, 0x31, 0xc9, 0x41, 0x39, 0xd1, 0x73, (body.len() + 13) as u8, 0x46, 0x0f, 0xb6, 0x04, 0x09]);
    o.extend(body);
    o.extend([0x41, 0xff, 0xc1, 0x41, 0x39, 0xd1, 0x72, (256 - body.len() - 13) as u8, 0x49, 0xc1, 0xe2, 0x20, 0x4c, 0x09, 0xd0, 0xc3]);
    o
}
const LANES: [u8; 3] = [0, 2, 3];
// One rule. careful: only what is allowed with what is known of the registers so far
fn rule(r: &mut Rng, careful: bool, ty: &mut [u8; 4], emitted: &mut bool) -> Vec<u8> {
    loop {
        let (x, y, z) = (LANES[r.below(3)], LANES[r.below(3)], LANES[r.below(3)]);
        let k = r.odd_byte();
        let set = [0x41, 0x0f, 0x92 + r.below(6) as u8, 0xc0 + z];
        let live = |a: u8| ty[a as usize] != 0;
        let (bx, by, bk) = (ty[x as usize] == 1, ty[y as usize] == 1, k < 2);
        let (ok, code, to, bit): (bool, Vec<u8>, u8, bool) = match r.below(9) {
            0 => (live(y), vec![0x45, 0x89, 0xc0 + 8 * y + x], x, by),
            1 => (live(x) && live(y), vec![0x45, 0x21, 0xc0 + 8 * y + x], x, bx || by),
            2 => (live(x) && live(y), vec![0x45, 0x09, 0xc0 + 8 * y + x], x, bx && by),
            3 => (live(x) && live(y), vec![0x45, 0x31, 0xc0 + 8 * y + x], x, bx && by || x == y),
            4 => { let d = [1, 4, 6][r.below(3)]; (live(x), vec![0x41, 0x80, 0xc0 + 8 * d + x, k], x, if d == 4 { bx || bk } else { bx && bk }) }
            5 => (live(x), vec![0x41, 0xf6, 0xd8 + x], x, false),
            6 => (live(x) && live(z), [&[0x41, 0x80, 0xf8 + x, k][..], &set].concat(), z, true),
            7 => (live(x) && live(y) && live(z), [&[0x45, 0x39, 0xc0 + 8 * y + x][..], &set].concat(), z, true),
            _ => {
                let ok = by && !*emitted;
                if ok || !careful { *emitted = true; return vec![0x44, 0x01, 0xc0 + 8 * y] }
                continue;
            }
        };
        if ok || !careful { ty[to as usize] = if bit { 1 } else { 2 }; return code }
    }
}
fn random_body(r: &mut Rng, careful: bool) -> Vec<u8> {
    let want = 6 + r.below(109);
    let want = if r.chance(2) { want / 3 + 6 } else { want };
    loop {
        let mut b = vec![];
        let mut ty = [2, 0, 2, 0];
        let mut e = false;
        while b.len() < want { b.extend(rule(r, careful, &mut ty, &mut e)) }
        if b.len() > 114 { continue }
        if careful && !e { continue }
        return b;
    }
}
fn images(r: &mut Rng) -> Vec<(u8, Vec<u8>)> {
    let mut v: Vec<(u8, Vec<u8>)> = vec![];
    for f in std::env::args().skip(5) { let b = std::fs::read(f).unwrap(); v.push((if b[0] == 0x48 { 1 } else { 2 }, b)) }
    for i in 0..4 { let w = 1 + i % 2; let b = random_body(r, true); v.push((w, framed(w, &b))) }
    v
}
fn mutants(r: &mut Rng, n: usize) {
    lengths(b'E');
    let v = images(r);
    for (way, c) in &v {
        record(b'E', *way, &[c]);
        record(b'E', 3 - *way, &[c]);
        for i in 0..c.len() { for b in 0..=255 { let mut m = c.clone(); m[i] = b; record(b'E', *way, &[&m]) } }
        for k in 0..c.len() { record(b'E', *way, &[&c[..k]]) }
        for b in 0..=255 { let mut m = c.clone(); m.push(b); record(b'E', *way, &[&m]) }
    }
    for _ in 0..n {
        let (way, c) = &v[r.below(v.len())];
        let mut c = c.clone();
        for _ in 0..1 + r.below(4) { let i = r.below(c.len()); c[i] = r.odd_byte() }
        record(b'E', *way, &[&c]);
    }
}
// Frames that fit bodies of every length, also too short and too long ones. Their jumps go where one byte can say
fn lengths(kind: u8) {
    let put = |way: u8, c: &[u8]| if kind == b'S' { record(kind, way, &[c, b"FT01\0\xff\0\0"]) } else { record(kind, way, &[c]) };
    for way in 1..=2 { for size in 0..=140usize {
        let mut b = vec![0x45, 0x31, 0xc0, 0x44, 0x01, 0xc0];
        while b.len() < size { if (size - b.len()) % 3 == 0 { b.extend([0x45, 0x89, 0xc0]) } else { b.extend([0x41, 0x80, 0xc8, 0]) } }
        b.truncate(size);
        put(way, &framed(way, &b));
        if size == 6 { let c = framed(way, &b); for k in 0..c.len() { put(way, &c[..k]) } }
    } }
}
const TWO: &[u8] = b"FT01\x01\xff\x01\0\xff\0\0";
// Every rule of the profile behind every combination of what can be known of the three registers, and then each register is
// counted, so that the answer shows what is known now. Also a second count, and none. kind: A or S
fn typing(kind: u8) {
    let set = |z: u8, cc: u8| vec![0x41, 0x0f, cc, 0xc0 + z];
    let bit = |z: u8| [vec![0x41, 0x80, 0xf8 + z, 1], set(z, 0x94)].concat();
    let copy = |x: u8, y: u8| vec![0x45, 0x89, 0xc0 + 8 * y + x];
    let count = |y: u8| vec![0x44, 0x01, 0xc0 + 8 * y];
    let mut rules: Vec<Vec<u8>> = vec![vec![]];
    for x in LANES {
        rules.push(vec![0x41, 0xf6, 0xd8 + x]);
        for y in LANES {
            for op in [0x89, 0x21, 0x09, 0x31] { rules.push(vec![0x45, op, 0xc0 + 8 * y + x]) }
            for z in LANES { rules.push([vec![0x45, 0x39, 0xc0 + 8 * y + x], set(z, 0x92)].concat()) }
        }
        for k in [0, 1, 2, 3, 127, 128, 254, 255] {
            for d in [1, 4, 6] { rules.push(vec![0x41, 0x80, 0xc0 + 8 * d + x, k]) }
            for z in LANES { rules.push([vec![0x41, 0x80, 0xf8 + x, k], set(z, 0x97)].concat()) }
        }
    }
    // each rule cut short by the end of the body
    for r in &rules { for k in 1..=r.len() {
        let c = framed(1, &[&[0x45, 0x31, 0xc0, 0x44, 0x01, 0xc0][..], &copy(3, 0), &r[..k.min(r.len())]].concat());
        if kind == b'A' { record(kind, 1, &[&c]) } else { record(kind, 1, &[&c, b"FT01\0\xff\0\0"]) }
    } }
    // every ending of the one instruction that counts, where all three registers hold a bit
    for m in 0..=255u8 {
        let c = framed(1, &[bit(0), bit(2), copy(3, 0), bit(3), vec![0x44, 0x01, m], copy(0, 0)].concat());
        if kind == b'A' { record(kind, 1, &[&c]) } else { record(kind, 1, &[&c, TWO]) }
    }
    for known in 0..12 {
        let mut before = vec![];
        if known / 4 > 0 { before.extend(copy(3, 0)) }
        if known / 4 > 1 { before.extend(bit(3)) }
        if known & 1 > 0 { before.extend(bit(0)) }
        if known & 2 > 0 { before.extend(bit(2)) }
        for r in &rules { for y in LANES { for more in 0..3 {
            let mut b = [before.clone(), r.clone()].concat();
            if more != 1 { b.extend(count(y)) }
            if more == 2 { b.extend(copy(2, 0)); b.extend(bit(2)); b.extend(count(2)) }
            while b.len() < 6 { b.extend(copy(0, 0)) }
            let c = framed(1 + known as u8 % 2, &b);
            if kind == b'A' { record(kind, 1 + known as u8 % 2, &[&c]) } else { record(kind, 1 + known as u8 % 2, &[&c, if known % 3 == 0 { TWO } else { b"FT01\0\xff\0\0" }]) }
        } } }
    }
}
// Every encoding of three and four bytes that could be a rule, alone in front of a body that is fine
fn encodings(kind: u8) {
    let end = [0x45, 0x31, 0xc0, 0x44, 0x01, 0xc0];
    let one = |b: &[u8]| { let c = framed(1, &[b, &end[..]].concat()); if kind == b'A' { record(kind, 1, &[&c]) } else { record(kind, 1, &[&c, b"FT01\0\xff\0\0"]) } };
    for p in [0x40, 0x41, 0x44, 0x45, 0x46, 0x49, 0x66] { for op in 0..=255 { for m in [0xc0, 0xc2, 0xd0, 0xda, 0xe0, 0xe2, 0xf0, 0xf2, 0xf8, 0xc1, 0xc8, 0xca, 0x82, 0x40, 0x00, 0xd1, 0xd8] { one(&[p, op, m]); one(&[p, op, m, 1]); } } }
    for m in 0..=255 { for (p, op) in [(0x45, 0x89), (0x45, 0x21), (0x45, 0x09), (0x45, 0x31), (0x45, 0x39), (0x41, 0x80), (0x41, 0xf6), (0x44, 0x01)] { one(&[p, op, m]); one(&[p, op, m, 1]); one(&[p, op, m, 0x41, 0x0f, 0x94, 0xc0]); one(&[p, op, m, 1, 0x41, 0x0f, 0x94, 0xc0]); } }
    for i in 0..4 { for v in 0..=255 { let mut s = [0x41, 0x0f, 0x94, 0xc2]; s[i] = v; one(&[&[0x41, 0x80, 0xf8, 7][..], &s].concat()); one(&[&[0x45, 0x39, 0xd0][..], &s].concat()); one(&s) } }
}
// The same, but only what the original refuses: quick
fn refusals(r: &mut Rng, n: usize) {
    lengths(b'E');
    for _ in 0..n { let way = 1 + r.below(2) as u8; let c = framed(way, &random_body(r, false)); if ef::check(abi_e(way), &c).is_err() { record(b'E', way, &[&c]) } }
    for (way, c) in &images(r) {
        for i in 0..c.len() { for b in 0..=255 { let mut m = c.clone(); m[i] = b; if ef::check(abi_e(*way), &m).is_err() { record(b'E', *way, &[&m]) } } }
        for k in 0..c.len() { record(b'E', *way, &[&c[..k]]) }
        for b in 0..=255 { let mut m = c.clone(); m.push(b); record(b'E', *way, &[&m]) }
    }
}
fn bodies(r: &mut Rng, n: usize) {
    for _ in 0..n {
        let way = 1 + r.below(2) as u8;
        let careful = !r.chance(5);
        let b = random_body(r, careful);
        record(b'E', way, &[&framed(way, &b)]);
    }
}
// The table a function has, its states numbered anew, and perhaps something changed in it
fn table_for(r: &mut Rng, way: u8, code: &[u8]) -> Vec<u8> {
    let t = ef::check(abi_e(way), code).unwrap();
    let (f, stored) = table_of(&t);
    let p = sf::Table::parse(&f).unwrap();
    let mut m = stored.len();
    let mut rows: Vec<Vec<(u8, bool)>> = (0..m).map(|s| p.row(s as u8).unwrap().iter().map(|x| (x.next, x.event)).collect()).collect();
    match r.below(8) {
        0 | 1 => {}
        2 => { let s = r.below(m); let b = r.below(256); rows[s][b].1 ^= true }
        3 => { let s = r.below(m); let b = r.below(256); rows[s][b].0 = r.below(m) as u8 }
        4 => { let s = r.below(m); let b = r.below(256); rows[s][b] = (r.below(m) as u8, r.chance(2)) }
        5 if m < 256 => { // a state more, with or without a way to it
            let k = r.below(m);
            let copy = rows[k].clone();
            rows.push(copy);
            m += 1;
            if r.chance(2) { let s = r.below(m); let b = r.below(256); rows[s][b].0 = (m - 1) as u8 }
        }
        6 if m > 1 => { // the last state becomes another one
            let to = r.below(m - 1) as u8;
            rows.pop();
            m -= 1;
            for row in &mut rows { for x in row { if x.0 as usize == m { x.0 = to } } }
        }
        _ => { let k = r.below(m.min(4)) + 1; rows = (0..k).map(|_| { let (a, b, c) = (r.odd_byte(), r.odd_byte(), r.byte()); (0..=255u8).map(|x| if x == a || x == b { (r.below(k) as u8, r.chance(2)) } else { (c % k as u8, false) }).collect() }).collect(); m = k }
    }
    // other numbers for all but the first
    let mut name: Vec<u8> = (0..m).map(|x| x as u8).collect();
    if r.chance(2) { for i in (2..m).rev() { let j = 1 + r.below(i); name.swap(i, j) } }
    let mut o = b"FT01".to_vec();
    o.push((m - 1) as u8);
    for s in 0..m {
        let from = name.iter().position(|&x| x as usize == s).unwrap();
        let mut said = None;
        for b in 0..256 {
            let now = (name[rows[from][b].0 as usize], rows[from][b].1 as u8);
            if said == Some(now) { let n = o.len(); o[n - 3] = b as u8 } else { o.extend([b as u8, now.0, now.1]); said = Some(now) }
        }
    }
    o
}
fn small_state(r: &mut Rng) -> (u8, Vec<u8>) {
    // Bodies whose states stay few, so that tables are not all of 256 rows
    loop {
        let way = 1 + r.below(2) as u8;
        let mut b = random_body(r, true);
        if b.len() > 106 { continue }
        match r.below(4) {
            0 => { let k = r.odd_byte(); b.extend([0x41, 0x80, 0xe2, k & 7]) }
            1 => { let k = r.odd_byte(); b.extend([0x41, 0x80, 0xfa, k, 0x41, 0x0f, 0x92 + r.below(6) as u8, 0xc2]) }
            2 => { let k = r.odd_byte(); b.extend([0x41, 0x80, 0xe2, k & 3, 0x41, 0xf6, 0xda]) }
            _ => {}
        }
        let c = framed(way, &b);
        if ef::check(abi_e(way), &c).is_err() { continue }
        return (way, c);
    }
}
fn proofs(r: &mut Rng, n: usize, kind: u8) {
    for _ in 0..n {
        let (way, mut c) = small_state(r);
        let mut t = table_for(r, way, &c);
        if r.chance(25) { let i = r.below(t.len()); t[i] = r.odd_byte() }
        if r.chance(25) { let i = r.below(c.len()); c[i] = r.byte() }
        let way = if r.chance(40) { 3 - way } else { way };
        if kind != b'C' { record(kind, way, &[&c, &t]); continue }
        let mut p = match sf::prove(abi_s(way), &c, &t) {
            Ok(p) => p.as_bytes().to_vec(),
            Err(_) => { let m = t[4] as usize + 1; let mut p = b"SF01".to_vec(); p.extend([way, (m - 1) as u8]); p.extend((0..m).map(|x| x as u8)); p }
        };
        match r.below(6) { 0 | 1 | 2 => {} 3 => { let i = r.below(p.len()); p[i] = r.odd_byte() } 4 => { let i = r.below(p.len()); let j = r.below(p.len()); p.swap(i, j) } _ => { if r.chance(2) { p.pop(); } else { p.push(r.byte()) } } }
        record(b'C', way, &[&c, &t, &p]);
    }
}
fn tables(r: &mut Rng, n: usize) {
    for i in 0..n {
        let mut t = if r.chance(3) { let (w, c) = small_state(r); table_for(r, w, &c) } else {
            let most = if r.chance(10) { 256 } else { 5 };
            let m = 1 + r.below(most);
            let mut t = b"FT01".to_vec();
            t.push((m - 1) as u8);
            for _ in 0..m { let mut from = 0usize; let mut said = (0, 9); while from < 256 { let to = if r.chance(3) { 255 } else { from + r.below(256 - from) }; let mut now = (r.below(m) as u8, r.below(2) as u8); if now == said { now.1 ^= 1 } t.extend([to as u8, now.0, now.1]); said = now; from = to + 1 } }
            t
        };
        for _ in 0..[0, 1, 1, 2][i % 4] { match r.below(6) { 0 => { t.pop(); } 1 => t.push(r.odd_byte()), 2 => { let i = r.below(t.len().max(1)); if i < t.len() { t.remove(i); } } _ => { let i = r.below(t.len().max(1)); if i < t.len() { t[i] = if r.chance(2) { r.odd_byte() } else { t[i].wrapping_add(1) } } } } }
        record(b'F', 1, &[&t]);
    }
}
fn main() {
    let a: Vec<String> = std::env::args().collect();
    if a.get(1).map(|s| s.as_str()) == Some("answers") { return answers() }
    let seed: u64 = a[3].parse().unwrap();
    let n: usize = a[4].parse().unwrap();
    let mut r = Rng(seed.wrapping_mul(0x9E3779B97F4A7C15) | 1);
    for _ in 0..20 { r.next(); }
    match a[2].as_str() {
        "threshold" => threshold_cases(&mut r, n),
        "mutants" => mutants(&mut r, n),
        "typing" => { lengths(b'A'); typing(b'A'); encodings(b'A') }
        "typing-proofs" => { lengths(b'S'); typing(b'S'); encodings(b'S') }
        "refusals" => refusals(&mut r, n),
        "bodies" => bodies(&mut r, n),
        "proofs" => proofs(&mut r, n, b'S'),
        "certificates" => proofs(&mut r, n, b'C'),
        "inputs" => proofs(&mut r, n, b'M'),
        "tables" => tables(&mut r, n),
        _ => panic!("no such kind"),
    }
}
