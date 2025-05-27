#include <stdio.h>

int does_not_change_value_via_address(int n) {
    n = 20;
    return n;
}

int main() {

    int m = 5;
//    printf("Before does_not_change: %d\n", m);
    int result = does_not_change_value_via_address(m);
//    printf("After does_not_change: %d\n", m);

    return 0;
}
