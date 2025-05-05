#include <stdio.h>

int add(int a, int b); // Forward declaration

int main() {
    printf("%d\n", add(3, 4)); // Should print 7
    return 0;
}

int add(int a, int b) {
    return a + b;
}