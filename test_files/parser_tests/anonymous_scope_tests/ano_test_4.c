#include <stdio.h>

int main() {
    int count = 0;

    {
        int temp = 5;
        count += temp;  // Modifies outer variable

        {
            int count = 100;  // New variable shadows outer count
            count += 10;      // Modifies inner count
            printf("Inner count: %d\n", count);
        }

        printf("Middle scope - count: %d, temp: %d\n", count, temp);
    }

    printf("Outer count: %d\n", count);
    // printf("temp: %d\n", temp);  // Would cause error - temp out of scope

    return 0;
}