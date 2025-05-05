#include <stdio.h>

void greet(char *name) {
    printf("Hello, %s!\n", name);
}

int main() {
    greet("World"); // Should print: Hello, World!
    return 0;
}