#include <stdio.h>

int main() {
    // Test scope of loop variables
    int sum = 0;

    for (int i = 0; i < 5; i++) {
        sum = sum + i;
    }
    printf("print i: %d\n", i);

    // Using i here would cause an error in proper scoping
    printf("Sum: %d\n", sum);

    // Test variable reuse
    for (int i = 10; i > 5; i--) {
        printf("Countdown: %d\n", i);
    }

    return 0;
}