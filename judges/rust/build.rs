// Emperor's two threshold receivers are single files with private functions. They are taken word for word; only the inner
// comments at the top go, and one line that lets the judge call the decoder is added behind them.
use std::{env, fs, path::Path};
fn main() {
    let out = env::var("OUT_DIR").unwrap();
    let base = "/home/claude/now/Emperor/languages/x86-64";
    for (from, to, more) in [
        ("two-abi/recognize.rs", "recognize.rs", "pub fn decoded(b: &[u8]) -> Option<(Abi, u64)> { decode(b) }\n"),
        ("check.rs", "check.rs", "pub fn classified(b: &[u8]) -> Option<u64> { classify(b).map(|x| x.1) }\n"),
    ] {
        let p = format!("{base}/{from}");
        println!("cargo:rerun-if-changed={p}");
        let t = fs::read_to_string(&p).unwrap();
        // check.rs also has a main and tests; the tests are cut off
        let t = t.split("#[cfg(test)]").next().unwrap().to_string();
        let t: String = t.lines().filter(|l| !l.starts_with("//!")).map(|l| format!("{l}\n")).collect();
        fs::write(Path::new(&out).join(to), t + more).unwrap();
    }
}
