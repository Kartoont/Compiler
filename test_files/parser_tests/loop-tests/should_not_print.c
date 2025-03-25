#include <stdio.h>
int main() {
  int x = 10;
  while (x < 5) {
    printf("This should not print\n");
    x++;
  }
}
