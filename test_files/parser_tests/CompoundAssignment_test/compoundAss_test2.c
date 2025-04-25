#include <stdio.h>

int main() {
    int arr[3] = {1, 2, 3};

    // Test Compound Assignment with Array
    arr[0] += 3;  // arr[0] = arr[0] + 3
    printf("arr[0] += 3: %d\n", arr[0]);  // Expected output: 4

    arr[1] *= 2;  // arr[1] = arr[1] * 2
    printf("arr[1] *= 2: %d\n", arr[1]);  // Expected output: 4

    arr[2] -= 1;  // arr[2] = arr[2] - 1
    printf("arr[2] -= 1: %d\n", arr[2]);  // Expected output: 2

    return 0;
}
