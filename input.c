#include <stdio.h>

int main() {
    int n = 0;
    int i = 1;
    while (i < 10) {
        n = n + i;
        printf("n = %d\n", n);
        i++;
    }

    return 0;
}