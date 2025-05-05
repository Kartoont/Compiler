#include <stdio.h>

void change_value_via_pointer(int *n) {
    *n = 20;
}

int main() {
    int m = 5;
    printf("Before change: %d\n", m);
    change_value_via_pointer(&m);
    printf("After change: %d\n", m);

    return 0;
}