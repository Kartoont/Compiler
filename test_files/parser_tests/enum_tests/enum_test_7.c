#include <stdio.h>

enum SYS_IO_ReceiverStatusBit {
    READY,
    BUSY,
    OFFLINE
};

int main() {
    enum SYS_IO_ReceiverStatusBit status = BUSY;

    {
        int x = 1 + 5 + OFFLINE; // OFFLINE is 2, dus x = 8

        while (x < 10) {
            int result = x * 2;

            if (x > 5) {
                result = result * x;
            }

            printf("%d\n", result); // Resultaat tonen
            x = x + 1;
        }
    }

    return 0;
}