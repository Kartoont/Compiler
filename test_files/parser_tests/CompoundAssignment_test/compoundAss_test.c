#include <stdio.h>

int main() {
    int x = 10;
    int y = 5;

    // Test Compound Assignments
    x += y;  // x = x + y; x becomes 15
    printf("x += y: %d\n", x);

    x -= y;  // x = x - y; x becomes 10
    printf("x -= y: %d\n", x);

    x *= y;  // x = x * y; x becomes 50
    printf("x *= y: %d\n", x);

    x /= y;  // x = x / y; x becomes 10
    printf("x /= y: %d\n", x);

    return 0;
}
