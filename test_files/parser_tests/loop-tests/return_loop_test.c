#include <stdio.h>

int main() {
    int i = 0;
    while (i < 5) {
        i = 0;
        while (i < 5) {
            printf("i: %d\n", i);
            i++;
        }
    }
}