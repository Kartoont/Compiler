#include <stdio.h>

enum Dir { NORTH, EAST, SOUTH, WEST };

int main() {
    enum Dir d = SOUTH;

    switch (d) {
        case NORTH:
            printf("Richting: NORTH\n");
            return 0;
        case EAST:
            printf("Richting: EAST\n");
            return 1;
        case SOUTH:
            printf("Richting: SOUTH\n");
            return 2;
        case WEST:
            printf("Richting: WEST\n");
            return 3;
        default:
            printf("Ongeldige richting!\n");
            return -1;
    }
}