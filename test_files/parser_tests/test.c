#include <stdio.h>
int main() {
    char numbers[5] = {'a', 'b', 'c','d', 'e'};
    char *p;

    p = numbers;
    printf("p = %c", *(p++));
    return 0;
}