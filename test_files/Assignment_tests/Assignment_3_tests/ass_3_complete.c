#include <stdio.h>    /* include stdio.h for printf/scanf */

/*
 * Multi‑line comment at the top of the file.
 * It should be preserved in the LLVM IR output.
 */

/* Single‑line block comment */

/* Yet another
   multi‑line
   comment */

int main() {
    // Simple scalar variable
    int x = 0;   // initialize x

    /* Read an integer from the user */
    printf("Enter an integer: ");
    scanf("%d", &x);

    // 1D array with static initializer
    int a1[3] = { 10, 20, 30 };

    // 2D array with static initializer
    int a2[2][3] = {
        { 1,  2,  3},
        { 4,  5,  6}
    };

    // 3D array with static initializer
    float a3[2][2][2] = {
        { { 1.0, 1.1 }, { 1.2, 1.3 } },
        { { 2.0, 2.1 }, { 2.2, 2.3 } }
    };

    // C‑string literal to char*
    char *msg = "Hello, LLVM IR!";

    printf("%s\n", msg);   // print string

    // Print the value of x in decimal and hex
    printf("You entered: %d (decimal), 0x%x (hex)\n", x, x);

    // Print contents of a1
    printf("a1 = [%d, %d, %d]\n", a1[0], a1[1], a1[2]);

    // Print contents of a2
    printf("a2 = [[%d, %d, %d],\n      [%d, %d, %d]]\n",
           a2[0][0], a2[0][1], a2[0][2],
           a2[1][0], a2[1][1], a2[1][2]);

    // Print contents of a3
    printf("a3 elements:\n");
    for (int i = 0; i < 2; i++) {
        for (int j = 0; j < 2; j++) {
            for (int k = 0; k < 2; k++) {
                printf(" a3[%d][%d][%d] = %f\n", i, j, k, a3[i][j][k]);
            }
        }
    }

    // Read and echo a character
    char c;
    printf("Enter a character: ");
    scanf(" %c", &c);  // note leading space to skip whitespace
    printf("You typed: %c\n", c);

    // Test floating‑point I/O
    float pi = 3.1415926535;
    printf("Pi ≈ %f\n", pi);

    // Print a literal percent sign
    printf("100%% sure!\n");

    return 0;  /* end of main */
}