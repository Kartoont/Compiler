#include "input.h"

#define PI 3.14159
#define RADIUS 10
#define HEIGHT 20

int main() {
    int area = PI * RADIUS * RADIUS;
    printf("Circle area: %d\n", area);

    int volume = PI * RADIUS * RADIUS * HEIGHT;
    printf("Cylinder volume: %d\n", volume);

    return 0;
}