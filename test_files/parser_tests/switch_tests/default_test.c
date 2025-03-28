// test_default.c - Testing default case
#include <stdio.h>

int main() {
    int x = 5;

    switch (x) {
        case 1:
            printf("x is 1\n");
            break;
        case 2:
            printf("x is 2\n");
            break;
        default:
            printf("x is neither 1 nor 2\n");
            break;
    }

    return 0;
}