#include <stdio.h>

int main() {
    int i;

    while (i < 1) {
        printf("This should print once\n");
        i++;
    }

    for (i = 0; i < 10; i++) {
      if (i == 4) {
        continue;
      }
      printf("%d\n", i);
    }
    return 0;
}
