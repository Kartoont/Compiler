#include <stdio.h>

int sum (int a, int b) {
    return a + b;
}

int product (int a, int b) {
    return a * b;
}

int main(){

   int a = 4;

    int b = sum(a, 5);

    int c = product(a, b);

    printf("Sum: %d\n", b);
    printf("Product: %d\n", c);


    return 0;
}