#include <stdio.h>

int main() {
    int x = 5;

    {
        int x = 10;

        if(x > 7) {
            int x = 15;
            printf("If block x: %d\n", x);
        } else {
            int x = 25;
            printf("Else block x: %d\n", x);
        }

        printf("After conditional x: %d\n", x);
    }

    printf("Outer x: %d\n", x);
    return 0;
}