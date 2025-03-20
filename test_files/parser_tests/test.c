#include <stdio.h>
int main() {
    int a[2];

    printf("Geef twee gehele getallen in: ");
    scanf("%d %d", &a[0], &a[1]);

    printf("Eerste getal: %d\n", a[0]);
    printf("Tweede getal: %d\n", a[1]);
}