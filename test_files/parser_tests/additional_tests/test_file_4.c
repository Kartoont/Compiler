#include <stdio.h>

int main() {
    int matrix[2][2] = {{1, 2}, {3, 4}};
    printf("Matrix element (0,0): %d\n", matrix[0][0]);
    printf("Matrix element (0,1): %d\n", matrix[0][1]);
    printf("Matrix element (1,0): %d\n", matrix[1][0]);
    printf("Matrix element (1,1): %d\n", matrix[1][1]);
    return 0;
}