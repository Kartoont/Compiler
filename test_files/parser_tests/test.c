#include <stdio.h>
int main() {
    int a[5];

    printf("Geef 5 getallen in: ");
    scanf("%d %d %d %d %d", &a[0], &a[1], &a[2], &a[3], &a[4]);

    printf("De getallen zijn: \n");

    printf("%d %d %d %d %d\n", a[0], a[1], a[2], a[3], a[4]);

}