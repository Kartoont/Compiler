#include <stdio.h>

int main() {
    int x = 10;
    printf("Outer x: %d\n", x);

    {
        int x = 20;
        printf("Middle x: %d\n", x);

        {
            int x = 30;
            printf("Inner x: %d\n", x);
        }

        printf("Middle x after inner block: %d\n", x);
    }

    printf("Outer x after all blocks: %d\n", x);
    return 0;
}