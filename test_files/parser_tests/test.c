#include <stdio.h>

// Functie die het maximum van twee getallen retourneert
int  max(int a, int b) {
    if (a > b) {
        return a;
    } else {
        return b;
    }
}

int main() {
    int x = 5;
    int y = 10;
    int result = max(x, y);
    printf("Het maximum van %d en %d is %d\n", x, y, result);
    printf("Dit is een test van de parser.\n");
    printf("%d %d %d %d %d %d %d %d %d %d\n", 1, 2, 3, 4, 5, 6, 7, 8, 9, 10);
    return 0;
}