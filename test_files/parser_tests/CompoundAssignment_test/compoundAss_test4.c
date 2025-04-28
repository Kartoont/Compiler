#include <stdio.h>

int main() {
    int x = 3;
    int y = 2;

    // Test Compound Assignments with Expressions
    x += y * 2;  // x = x + (y * 2); x becomes 7
    printf("x += y * 2: %d\n", x);

    x *= (y + 1);  // x = x * (y + 1); x becomes 21
    printf("x *= (y + 1): %d\n", x);

    return 0;
}
