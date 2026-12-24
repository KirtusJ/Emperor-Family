// For judges/whole.py: runs a function of EF01 on this processor and compares it with a table, by counting.
#include <stdint.h>
#include <string.h>
typedef uint64_t (*fold)(const uint8_t *, uint32_t, uint8_t);
typedef uint32_t (*bound)(uint32_t);
// next[256 s + b], event[256 s + b]
static uint32_t by_table(const uint8_t *next, const uint8_t *event, const uint8_t *d, uint32_t n) {
    uint32_t s = 0, c = 0;
    for (uint32_t i = 0; i < n; i++) { uint32_t k = 256 * s + d[i]; c += event[k]; s = next[k]; }
    return c;
}
// The first input the function counts wrong: by length, then in the order of bytes, up to `most` bytes. -1: there is none
int first_wrong(fold f, const uint8_t *next, const uint8_t *event, int most, uint8_t *o) {
    for (int n = 1; n <= most; n++) {
        memset(o, 0, 8);
        for (;;) {
            if ((uint32_t)f(o, n, 0) != by_table(next, event, o, n)) return n;
            int i = n - 1;
            while (i >= 0 && ++o[i] == 0) i--;
            if (i < 0) break;
        }
    }
    return -1;
}
uint64_t call_fold(fold f, const uint8_t *d, uint32_t n, uint8_t s) { return f(d, n, s); }
uint32_t call_bound(bound f, uint32_t x) { return f(x); }
