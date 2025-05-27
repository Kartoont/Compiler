#include <stdio.h>

typedef int int32_t;

int main() {
    int32_t x = 6;
    int32_t y = 7;

//    printf("Point p1: (%d, %d)\n", x, y);

    x = 10;
    y = 20;

//    printf("Point p1: (%d, %d)\n", x, y);

    int32_t *p2;
    p2 = &x;
    *p2 = 6;
//    printf("Point p2: (%d, %d)\n", *p2, *(p2 + 1));

    return 0;
}
