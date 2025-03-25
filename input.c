#include <stdio.h>

int main() {
    // Nested while loops
    int i = 0;
    while (i < 3) {
        int j = 0;
        while (j < 2) {
            printf("Nested while: i=%d, j=%d\n", i, j);
            j++;
        }
        i++;
    }

    // Nested for-do-while
    for (int x = 0; x < 2; x++) {
        int y = 0;
        do {
            printf("For-do-while: x=%d, y=%d\n", x, y);
            y++;
        } while (y < 2);
    }

    return 0;
}
