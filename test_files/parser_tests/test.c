#include <stdio.h>

// Functie die het maximum van twee getallen retourneert
int  max(int a, int b) {
    if (a > b) {
        printf("Waarde: %d is groter dan %d\n", a, b);
        return a;
    } else {
        printf("Waarde: %d is kleiner dan of gelijk aan %d\n", a, b);
        return b;
    }
}

int main() {
    int x = 5;
    int y = 10;
    int result = max(x, y);
    printf("Het maximum van %d en %d is %d\n", x, y, result);
    printf("Dit is een test van de parser.\n");
    return 0;
}