#include <stdio.h>
int main() {
  for (int i = 0, j = 4; i < j; i++, j--) {
    printf("i = %d\n", i);
    printf("j = %d\n", j);
  }
}
