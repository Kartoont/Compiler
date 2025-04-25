#include <stdio.h>

int main() {
    int x = 10;
    int y = 5;

    // Test Compound Assignment with Conditions
    if (x > y) {
        x -= y;  // x = x - y; x becomes 5
    }
    printf("x -= y with condition: %d\n", x);  // Expected output: 5

    if (y < x) {
        x += y;  // x = x + y; x becomes 10
    }
    printf("x += y with condition: %d\n", x);  // Expected output: 10

    return 0;
}
