#include <stdio.h>

struct Point {
    float x;
    float y;
};

int main() {
    struct Point p1;

    p1.x = 10.0;
    p1.y = 20.0;
    printf("Point p1: (%f, %f)\n", p1.x, p1.y);

    struct Point *p2;
    p2 = &p1;

    p2->x = 30.0;
    p2->y = 40.0;
    printf("Point p2: (%f, %f)\n", p2->x, p2->y);

    printf("Point p1 after p2 modification: (%f, %f)\n", p1.x, p1.y);

    return 0;
}


#include <stdio.h>

int main(){
    char s[10] = "stringhe";

    s[0] = 'a';



    s[1] = 101;

    printf("%s", s);

    char* str = "string he";
    printf("%s", str);
    return 0;
}