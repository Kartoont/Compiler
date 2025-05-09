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
    int x = 10;
    int y = 20;
    int resultaat = max(x, y);
    printf("Het maximum is: %d\n", resultaat);
    return 0;
    printf("THIS IS NOT COMPILED\n");

}