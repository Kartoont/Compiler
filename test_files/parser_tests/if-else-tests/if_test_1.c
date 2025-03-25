#include <stdio.h>

int main() {
    int a = 10;
    int b = 20;

    // Simpel if-statement
    if (a < b) {
        printf("a is kleiner dan b\n");
    }

    // if-else
    if (a > b) {
        printf("a is groter dan b\n");
    } else {
        printf("a is niet groter dan b\n");
    }

    // if - else if - else
    if (a == b) {
        printf("a is gelijk aan b\n");
    } else if (a < b) {
        printf("a is nog steeds kleiner dan b\n");
    } else {
        printf("geen van bovenstaande\n");
    }

    // Geneste if
    if (a < b) {
        if (a > 5) {
            printf("a is tussen 5 en b\n");
        }
    }

    return 0;
}