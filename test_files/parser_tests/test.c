#include <stdio.h>

int main(){

   int a[4] = {1, 2, 3, 4};

   //scanf
   for(int i = 0; i < 4; i++) {
       scanf("%d", &a[i]);
       printf("\n");
    }


    for(int i = 0; i < 4; i++) {
        printf("Element %d: %d\n", i, a[i]);
    }

    char c[4] = {'a', 'b', 'c', 'd'};

    //scanf
    for(int i = 0; i < 4; i++) {
        scanf(" %c", &c[i]);
    }

    for(int i = 0; i < 4; i++) {
        printf("Character %d: %c\n", i, c[i]);
    }
}