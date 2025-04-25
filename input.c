#include <stdio.h>

#define DEBUG 1
#define MAX_SIZE 100
#define VERSION "1.0"
#define AUTHOR "Student"

int main() {
    printf("Program %s by %s\n", VERSION, AUTHOR);

    int array[MAX_SIZE];
    printf("Array size: %d\n", MAX_SIZE);

    if(DEBUG) {
       printf("Debug mode enabled\n");
    }

    return 0;
}
