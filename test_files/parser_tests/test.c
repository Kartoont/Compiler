#include <stdio.h>
int main() {
    int x = 4;
    int y = 5;

    const int* ptr = &x;
    ptr++;
    ptr--;

    int is_x = (ptr == &x);
    int is_y = (ptr == &y);
    is_y = (&x != ptr);

    float* ptr2 = 0;

    ptr2 >= ptr;
    ptr2 <= ptr;
    ptr > &x;
    ptr < (int*)32;

    int num_skip_elements = 4;

    ptr = ptr + 4*num_skip_elements;
    printf("%d %d %d %d", is_x, is_y, ptr2, num_skip_elements);
}
