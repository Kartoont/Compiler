#include <stdio.h>

int factorial(const int n) {
    if (n <= 1) {
        return 1;
    }
    return n * factorial(n - 1);
}

int main() {
    const int a = 5;
    printf("5! = %d\n", factorial(a));
    return 0;
}