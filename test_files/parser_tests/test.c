#include <stdio.h>

int x = 5;   // initialize x

int y[4] = {1, 2, 3, 4}; // initialize y

int main() {
    int arr[] = {10, 20, 30};
    int *p = arr;

    printf("Eerste element: %d\n", p[0]);
    return 0;
}