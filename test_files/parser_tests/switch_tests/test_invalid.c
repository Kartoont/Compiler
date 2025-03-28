// test_invalid.c - Cases that should fail semantic analysis
#include <stdio.h>

int main() {
    int x = 5;
    int y = 10;

    // These cases should be rejected - non-constant expressions
    switch (x) {
        case x + y:         // Invalid: non-constant expression
            printf("Case 1\n");
            break;
        case y:             // Invalid: y is not a constant
            printf("Case 2\n");
            break;
        case x == 5:        // Invalid: comparison is not a constant
            printf("Case 3\n");
            break;
    }

    return 0;
}