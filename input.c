// pointer_assignment.c
#include <stdio.h>

int main() {
    int arr[3] = {1, 2, 3};
    int *p = arr;

    int result = *p;
    int result2 = *(p + 1);
    printf("%d \n", result);
    printf("%d", result2);
    return 0;
}