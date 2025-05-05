#include <stdio.h>

typedef struct {
    int x;
    int y;
} Calculator;

int add_numbers(int a, int b) {
    return a + b;
}

int main() {
    Calculator calc;
    calc.x = 10;
    calc.y = 20;
    calc.add = add_numbers;

    int result = calc.add(calc.x, calc.y);
    printf("Result: %d\n", result);

    return 0;
}