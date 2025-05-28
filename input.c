#include <stdio.h>

typedef struct {
    float x;
    float y;
} Point ;

int main() {
    float f = 5.9;
    printf("Float value: %f\n", f);

    Point p1;

    p1.x = 10.0;
    p1.y = 20.0;
    printf("Point p1: (%f, %f)\n", p1.x, p1.y);

    Point *p2;
    p2 = &p1;

    p2->x = 30.0;
    p2->y = 40.0;
    printf("Point p2: (%f, %f)\n", p2->x, p2->y);

    printf("Point p1 after p2 modification: (%f, %f)\n", p1.x, p1.y);

    return 0;
}
