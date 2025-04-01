#include <stdio.h>

int main() {
    int a = 5;
    int b = 10;
    int c = 15;
    int d = 5;
    float x = 7.5;
    float y = 12.3;
    int result = 0;


    if (a > b && c < d) {
        printf("Branch 2.1: a > b AND c < d \n");
    } else if ((b - a) * 2 == c && d != 0) {
        printf("Branch 2.2: (b - a) * 2 == c AND d != 0 (should execute)\n");

        if (x / y < 1.0) {
            printf("Branch 2.2.1: x / y < 1.0 \n");
        } else if (x / y > 2.0) {
            printf("Branch 2.2.2: x / y > 2.0 \n");
        } else {
            printf("Branch 2.2.3: 1.0 <= x / y <= 2.0 \n");
        }

    } else if (a == d || b != c) {
        printf("Branch 2.3: a == d OR b != c\n");
    } else {
        printf("Branch 2.4: None of the above \n");
    }


    return 0;
}