// test_fallthrough.c - Testing fall-through behavior
#include <stdio.h>

int main() {
    int x = 2;

    switch (x) {
        case 1:
            printf("x is 1\n");
            // Intentional fall-through
        case 2:
            printf("x is 1 or 2\n");
            break;
        case 3:
        case 4:
            printf("x is 3 or 4\n");
            break;
    }

    return 0;
}