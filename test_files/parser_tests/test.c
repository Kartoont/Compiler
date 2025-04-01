#include <stdio.h>

int main() {
    int a = 5;
    int b = 10;
    int c = 15;
    int d = 5;
    float x = 7.5;
    float y = 12.3;

    int result = 0;

    printf("%d\n",!(c / a) && (d * 5 / a >= c));

    if (!(c / a) && (d * 5 / a >= c)) {
        printf("Branch 5.1: Deeply nested true condition (should execute)\n");
    } else {
        printf("Branch 5.2: Deeply nested false condition (shouldn't execute)\n");}

    return 0;
}