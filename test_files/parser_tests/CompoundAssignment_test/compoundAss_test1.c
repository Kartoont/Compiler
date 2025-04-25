#include <stdio.h>

int main() {
    int x = 0;

    // Test Compound Assignment in Loops
    for (int i = 0; i < 5; i++) {
        x += 2;  // x = x + 2
    }
    printf("x += 2 in loop: %d\n", x);  // Expected output: 10

    return 0;
}
