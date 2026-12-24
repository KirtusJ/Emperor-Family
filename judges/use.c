/* Two functions made by the command, linked into an ordinary program. Counts CR LF in standard input, read in pieces of 7 bytes */
#include <stdio.h>
#include "budget.h"
#include "crlf.h"
int main(void) {
    uint8_t d[7], s = 0;
    uint64_t total = 0;
    size_t n;
    while ((n = fread(d, 1, sizeof d, stdin)) > 0) { uint64_t r = crlf(d, (uint32_t)n, s); total += (uint32_t)r; s = (uint8_t)(r >> 32); }
    printf("%lu line ends, %u %u\n", (unsigned long)total, budget(7812500), budget(7812501));
    return 0;
}
