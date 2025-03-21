// pointer_assignment.c
#include <stdio.h>

int main() {
    int numbers[5] = {10, 20, 30, 40, 50};
    int *p;

    // Assignment
    p = numbers;
    printf("Initial p points to: %d\n", *p);

    // Null assignment
    p = 0;

    // Re-assignment
    p = numbers;
    p = p + 2;
    printf("After reassignment: %d\n", *p);

    return 0;
}
