#include <stdio.h>
enum State { OFF, ON };

struct Device {
    enum State st;
};

int main() {
    struct Device d;
    d.st = ON;
    printf("State: %d\n", d.st);
    return 1;
}