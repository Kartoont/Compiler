#include <stdio.h>
enum State { OFF = 5, ON = 6};

struct Device {
    enum State st;
};

int main() {
    struct Device d;
    d.st = ON;
    printf("State: %d\n", d.st);
    return 1;
}