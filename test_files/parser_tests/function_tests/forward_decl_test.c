#include <stdio.h>
// Forward declaration of the function
void myFunction();

int main() {
    // Call the function before its definition
    myFunction();
    return 0;
}

// Definition of the function
void myFunction() {
     printf("Hello, I am myFunction!\n");
}
