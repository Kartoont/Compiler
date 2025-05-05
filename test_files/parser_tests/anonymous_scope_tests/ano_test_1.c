#include <stdio.h>

int main() {
    int a = 1;
    int b = 2;
    printf("Outer: a=%d, b=%d\n", a, b);

    {
        int a = 10;      // Shadows outer a
        printf("Block 1: a=%d, b=%d\n", a, b);  // b from outer scope

        {
            int b = 20;  // Shadows outer b
            printf("Block 2: a=%d, b=%d\n", a, b);
        }

        printf("Block 1 again: a=%d, b=%d\n", a, b);
    }

    printf("Outer again: a=%d, b=%d\n", a, b);
    return 0;
}