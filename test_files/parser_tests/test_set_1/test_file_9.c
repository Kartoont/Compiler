#include <stdio.h>
int main() {
int x = 5;
x--;

int z = x--;
x = x-- + z--;

--x;

const int l = 5;
printf("%d\n", l);
printf("%d\n", x);
printf("%d\n", z);
}
