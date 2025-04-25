#include <stdio.h>

void myFunction(const int a, int b);

int main() {
    myFunction(5, 10);
    return 0;
}

void myFunction(const int a, int b) {
    printf("a: %d, b: %d\n", a, b);
}
