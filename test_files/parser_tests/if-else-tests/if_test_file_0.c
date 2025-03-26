#include <stdio.h>

int main() {
    int a = 5;
    int b = 10;
    int c = 15;
    int d = 5;
    float x = 7.5;
    float y = 12.3;
    int result = 0;

    if (a < x) {
        if (b > c || d == a) {
            printf("Branch 1.1: b > c OR d == a (should execute)\n");
            if (!(c / a == 3)) {
                printf("Branch 1.1.1: NOT(c / a == 3) (shouldn't execute)\n");
            } else {
                printf("Branch 1.1.2: c / a == 3 (should execute)\n");

                if (x + y > b + c) {
                    printf("Branch 1.1.2.1: x + y > b + c (should execute)\n");
                }
            }
        } else if (x * 2 <= y + a) {
            printf("Branch 1.2: x * 2 <= y + a (shouldn't execute)\n");
        }
    } else {
        printf("Branch 1.3: a >= x (shouldn't execute)\n");
    }

    if (a > b && c < d) {
        printf("Branch 2.1: a > b AND c < d (shouldn't execute)\n");
    } else if ((b - a) * 2 == c && d != 0) {
        printf("Branch 2.2: (b - a) * 2 == c AND d != 0 (should execute)\n");

        if (x / y < 1.0) {
            printf("Branch 2.2.1: x / y < 1.0 (should execute)\n");
        } else if (x / y > 2.0) {
            printf("Branch 2.2.2: x / y > 2.0 (shouldn't execute)\n");
        } else {
            printf("Branch 2.2.3: 1.0 <= x / y <= 2.0 (shouldn't execute)\n");
        }

    } else if (a == d || b != c) {
        printf("Branch 2.3: a == d OR b != c (shouldn't execute due to short-circuit)\n");
    } else {
        printf("Branch 2.4: None of the above (shouldn't execute)\n");
    }

    result = 0;
    if ((result = a + b) > c) {
        printf("Branch 4.1: (result = a + b) > c, result=%d (shouldn't execute)\n", result);
    } else if ((result *= 2) < c * 2) {
        printf("Branch 4.2: (result *= 2) < c * 2, result=%d (should execute)\n", result);
    } else if ((result = result + c) > 100) {
        printf("Branch 4.3: (result = result + c) > 100, result=%d (shouldn't execute)\n", result);
    } else {
        printf("Branch 4.4: None of the above, result=%d (shouldn't execute)\n", result);
    }

    if (a <= d) {
        if (b >= a * 2) {
            if (c > b && x < y) {
                if (!(c % a) && (d * 5 / a >= c)) {
                    printf("Branch 5.1: Deeply nested true condition (should execute)\n");
                } else {
                    printf("Branch 5.2: Deeply nested false condition (shouldn't execute)\n");
                }
            } else if (c <= b || x >= y) {
                printf("Branch 5.3: Middle nested false condition (shouldn't execute)\n");
            }
        } else {
            printf("Branch 5.4: Outer nested false condition (shouldn't execute)\n");
        }
    }

    if (5 + 5 == 10) {
        if ((a * b) / c + d == 8) {
            printf("Branch 6.1: Complex arithmetic true condition (should execute)\n");
        } else {
            printf("Branch 6.2: Complex arithmetic false condition (shouldn't execute)\n");
        }
    }

    if (x - 7.5 == 0.0) {
        printf("Branch 7.1: Exact float comparison (should execute)\n");

        if (x + 0.1 > y - 4.7) {
            printf("Branch 7.1.1: Float arithmetic comparison (should execute)\n");
        } else {
            printf("Branch 7.1.2: Float arithmetic else branch (shouldn't execute)\n");
        }
    }

    return 0;
}