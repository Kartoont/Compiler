#include <stdio.h>

// --- Enum-definitie en gebruik van enum-constanten in expressies ---
enum SYS_IO_ReceiverStatusBit {
    READY,    // 0
    BUSY,     // 1
    OFFLINE   // 2
};

enum Color { RED, GREEN, BLUE };

// Hulpfunctie met een for‑loop, break en continue
int factorial(int n) {
    int result = 1;
    for (int i = 1; i <= n; i++) {
        if (i == 5) {
            continue;    // sla 5 over
        }
        result *= i;
        if (result > 100) {
            break;       // voortijdig stoppen als te groot
        }
    }
    return result;
}

int main() {
    // --- Testen van enum SYS_IO_ReceiverStatusBit ---
    enum SYS_IO_ReceiverStatusBit status = BUSY;
    printf("Status (int): %d\n", status);
    // Rekenen met enum‑constanten
    int combined = READY + OFFLINE + 3;
    printf("READY + OFFLINE + 3 = %d\n", combined);

    // --- Testen van een tweede enum en rekenen daarmee ---
    enum Color c = GREEN;
    enum Color next = RED + 2;
    printf("Color c = %d, RED+2 = %d\n", c, next);

    // --- Anonieme scope en variabel shadowing ---
    int x = 10;
    {
        int x = 20;  // shadowed
        printf("Inner x = %d\n", x);
    }
    printf("Outer x = %d\n", x);

    // --- While‑loop met continue en break ---
    int count = 0;
    while (count < 5) {
        count++;
        if (count % 2 == 0) {
            continue;  // even getallen overslaan
        }
        printf("Odd count: %d\n", count);
        if (count == 3) {
            break;     // stoppen bij 3
        }
    }

    // --- For‑loop via hulpfunctie en printf ---
    int f = factorial(7);
    printf("Factorial(7) (met skip 5 en stop>100) = %d\n", f);

    // --- If / else if / else keten ---
    int val = -1;
    if (val > 0) {
        printf("val is positief\n");
    } else if (val == 0) {
        printf("val is nul\n");
    } else {
        printf("val is negatief\n");
    }

    // --- Switch‑statement met case, default, break, en anonieme scope binnen case ---
    int day = 3;
    switch (day) {
        case 1:
            printf("Maandag\n");
            break;
        case 2:
            printf("Dinsdag\n");
            break;
        case 3:
        {
            // Anonieme blok om variabelen te mogen declareren in een case
            int temp = day * 10;
            printf("Woensdag (temp = %d)\n", temp);
            break;
        }
        default:
            printf("Andere dag\n");
    }

    return 0;
}