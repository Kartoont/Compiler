#include <stdio.h>

int main() {
    float input;
    printf("Enter a floating-point number: ");
    scanf("%f", &input);
    printf("You entered: %f\n", input);
    if (input > 0) {
        printf("The number is positive.\n");
    } else if (input < 0) {
        printf("The number is negative.\n");
    } else {
        printf("The number is zero.\n");
    }
    return 0;
}


