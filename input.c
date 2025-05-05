#include <stdio.h>

void myFunction();

int main() {
    myFunction();
    return 0;
}

// Definition of the function
void myFunction() {
     int a = 5;
     printf("a = %d\n", a);
}
