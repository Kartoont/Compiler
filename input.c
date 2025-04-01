#include <stdio.h>

int globalInt = 10;
float globalFloat = 3.14;
char globalChar = 'A';
enum Color { RED, GREEN, BLUE };

enum Color globalColor = BLUE;

int* intPtr;
float* floatPtr;
char* charPtr;
enum Color* colorPtr;

int main() {
    intPtr = &globalInt;
    floatPtr = &globalFloat;
    charPtr = &globalChar;
    colorPtr = &globalColor;

    printf("Global int value: %d\n", *intPtr);
    printf("Global float value: %.2f\n", *floatPtr);
    printf("Global char value: %c\n", *charPtr);
    printf("Global enum value: %d (BLUE)\n", *colorPtr);

    return 0;
}
