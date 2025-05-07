#include <stdio.h>

int test_function_early_exit() {
    int status = 10;
    printf("Status initialized to: %d\n", status);

    status = status + 5; // status is now 15
    printf("Status updated to: %d\n", status);

    return status; // Function should return 15 here.

    // ---- Unreachable code ----
    // The LLVM IR should NOT contain instructions corresponding to these lines.
    status = 999;
    printf("This message should NOT be in the output, nor its LLVM IR generated. Status: %d\n", status);
    int another_var = status * 2;
    printf("Another_var: %d\n", another_var);
    // ---- End of Unreachable code ----
}


int test_conditional_return(int condition) {
    if (condition > 0) {
        printf("Condition is positive. Returning 1.\n");
        return 1;
        // ---- Unreachable code in if-block ----
        printf("This is after return in if-block. Should not appear.\n");
        int local_val = 100;
        // ---- End of Unreachable code in if-block ----
    }

    printf("Condition is not positive. Returning 0.\n");
    return 0;
    // ---- Unreachable code after final return in this path ----
    printf("This is after the final return in else-path. Should not appear.\n");
    // ---- End of Unreachable code ----
}

int main() {
    int result1;
    int result2;
    int result3;

    printf("--- Testing test_function_early_exit ---\n");
    result1 = test_function_early_exit();
    printf("Result from test_function_early_exit: %d\n", result1); // Expected: 15
    printf("----------------------------------------\n\n");

    printf("--- Testing test_conditional_return (condition > 0) ---\n");
    result2 = test_conditional_return(10);
    printf("Result from test_conditional_return(10): %d\n", result2); // Expected: 1
    printf("-----------------------------------------------------\n\n");

    printf("--- Testing test_conditional_return (condition <= 0) ---\n");
    result3 = test_conditional_return(-5);
    printf("Result from test_conditional_return(-5): %d\n", result3); // Expected: 0
    printf("------------------------------------------------------\n\n");

    return 0;
}