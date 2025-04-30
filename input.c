#include <stdio.h>

struct Point {
    int x;
    int y;
};

int main() {
    int a = 5;
    int* p_a;
    p_a = &a; // Initialize p_a to point to a

    struct Point p1;

    p1.x = 10;
    p1.y = 20;
    printf("Point p1: (%d, %d)\n", p1.x, p1.y);

    struct Point *p2;
    p2 = &p1; // Initialize p2 to point to p1
    // Now p2 points to p1, so we can access p1's members through p2
    p2->x = 30;
    p2->y = 40;
    printf("Point p2: (%d, %d)\n", p2->x, p2->y);
    // p2->x and p2->y now refer to the same memory as p1.x and p1.y
    // So the values of p1.x and p1.y have changed
    printf("Point p1 after p2 modification: (%d, %d)\n", p1.x, p1.y);

    return 0;
}
