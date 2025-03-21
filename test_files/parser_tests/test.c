#include <stdio.h>

int main() {
    int nums[5] = {10, 20, 30, 40, 50};

    // Explicitly get address of first element
    int *p = nums[0];

    printf("Initial: *p = %d\n", *p);

    p++;
    printf("After p++: *p = %d\n", *p);

    p--;
    printf("After p--: *p = %d\n", *p);

    p = p + 2;
    printf("After p+2: *p = %d\n", *p);

    p = p - 1;
    printf("After p-1: *p = %d\n", *p);

    return 0;
}