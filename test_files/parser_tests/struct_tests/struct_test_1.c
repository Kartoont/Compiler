#include <stdio.h>

struct Point {
    int x;
    int y;

    char name[1];
};

int main() {
    struct Point p1;

    p1.x = 10;
    p1.y = 20;
    p1.name[0] = 'A';

    printf("Point p1: (%d, %d)\n", p1.x, p1.y);
    printf("Point p1 name: %s\n", p1.name);


    struct Point *p2;
    p2 = &p1;

    p2->x = 30;
    p2->y = 40;
    printf("Point p2: (%d, %d)\n", p2->x, p2->y);

    printf("Point p1 after p2 modification: (%d, %d)\n", p1.x, p1.y);

    return 0;
}
