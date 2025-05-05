#include <stdio.h>

void modifyByValue(int x) {
    x = 100;
}

void modifyByReference(int *x) {
    *x = 100;
}

int main() {
    int a = 1;
    int b = 1;
    modifyByValue(a);
    modifyByReference(&b);
    printf("%d %d\n", a, b); // Should print: 1 100
    return 0;
}