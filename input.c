// pointer_assignment.c
#include <stdio.h>

int main() {
    char numbers[5] = {'a', 'b', 'c', 'd', 'e'};
    char *p;

    p = numbers;

    printf("p = %c\n", *(p++));
    printf("p = %c\n", *p);
    p++;
    printf("p = %c\n", *p);
    p = p + 1;
    printf("p = %c\n", *p);
    p++;
    printf("p = %c\n", *p);

    return 0;
}