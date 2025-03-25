#include <stdio.h>

int main() {
    int a = 10;
    int b = 20;
    int c = 10;
    float d = 15.5;
    int x = 0;

    if (a < b) {
        printf("Test 1: a is kleiner dan b\n");
    } else {
        printf("Test 1: a is niet kleiner dan b\n");
    }

    if (a > b) {
        printf("Test 2.1: a is groter dan b\n");
    } else if (a == c) {
        printf("Test 2.2: a is gelijk aan c\n");
    } else if (a != d) {
        printf("Test 2.3: a is niet gelijk aan d\n");
    } else {
        printf("Test 2.4: Geen van bovenstaande voorwaarden is waar\n");
    }

    if (a <= c) {
        printf("Test 3: Buitenste if - a <= c\n");

        if (b > d) {
            printf("Test 3.1: Geneste if - b > d\n");
        } else {
            printf("Test 3.1: Geneste else - b <= d\n");
        }

        if (b == c) {
            printf("Test 3.2: Nog een geneste if - b == c\n");
        } else if (b >= a + c) {
            printf("Test 3.2: Geneste elseif - b >= a + c\n");

            if (a * 2 == b) {
                printf("Test 3.2.1: Dubbel geneste if - a * 2 == b\n");
            } else {
                printf("Test 3.2.1: Dubbel geneste else - a * 2 != b\n");
            }
        }
    }

    if (a + b > c * 2) {
        printf("Test 4: a + b > c * 2\n");
    } else if ((a + c) * 2 <= b + 10) {
        printf("Test 4: (a + c) * 2 <= b + 10\n");
    }

    if (a < b && c == a) {
        printf("Test 5: a < b EN c == a\n");

        if (b > a || d < c) {
            printf("Test 5.1: b > a OF d < c\n");

            if (!(a > c)) {
                printf("Test 5.1.1: NIET (a > c)\n");
            }
        }
    } else if (a >= 0) {
        if (b / a == 2) {
            printf("Test 5.2: b / a == 2\n");
        } else {
            printf("Test 5.2: b / a != 2\n");
        }
    } else {
        printf("Test 5.3: a < 0\n");
    }

    return 0;
}