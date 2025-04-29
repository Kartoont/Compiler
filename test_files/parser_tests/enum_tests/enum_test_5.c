enum Dir { NORTH, EAST, SOUTH, WEST };

int main() {
    enum Dir d = SOUTH;
    switch (d) {
        case NORTH: return 0;
        case EAST:  return 1;
        case SOUTH: return 2;
        default:    return -1;
    }
}