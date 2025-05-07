#include <stdio.h>

// Test function for the 'break' keyword
void test_break_unreachable() {
    printf("Starting test_break_unreachable...\n");
    int i = 0;
    int sum_before_break = 0;

    while (i < 10) {
        sum_before_break += i;
        printf("Current i: %d, sum_before_break: %d\n", i, sum_before_break);

        if (i == 3) {
            printf("Condition i == 3 met. Breaking loop.\n");
            break;
            // Unreachable code after break:
            // These lines should not have corresponding LLVM IR generated
            // in the execution path of this 'if' block.
            printf("This printf is AFTER break. Should NOT be generated.\n");
            sum_before_break = -100; // This assignment should not be generated.
        }
        i++;
    }
    // Expected: i should be 3, sum_before_break should be 0+1+2+3 = 6
    printf("After break loop: i = %d, sum_before_break = %d\n", i, sum_before_break);
    printf("Finished test_break_unreachable.\n\n");
}

// Test function for the 'continue' keyword
void test_continue_unreachable() {
    printf("Starting test_continue_unreachable...\n");
    int k;
    int iterations_skipped = 0;
    int iterations_processed = 0;

    for (k = 0; k < 5; k++) {
        printf("Loop top: k = %d\n", k);

        if (k == 1 || k == 3) {
            printf("Condition (k == %d) met. Continuing to next iteration.\n", k);
            iterations_skipped++;
            continue;
            // Unreachable code after continue:
            // These lines should not have corresponding LLVM IR generated
            // in the execution path of this 'if' block.
            printf("This printf is AFTER continue. Should NOT be generated for k=%d.\n", k);
            iterations_processed--; // This modification should not be generated.
        }

        iterations_processed++;
        printf("Processing bottom of loop for k = %d. Iterations processed: %d\n", k, iterations_processed);
    }
    // Expected: Loop runs for k = 0, 1, 2, 3, 4
    // Skipped iterations (k=1, k=3): iterations_skipped = 2
    // Processed iterations (k=0, k=2, k=4): iterations_processed = 3
    printf("After continue loop: k = %d, iterations_skipped = %d, iterations_processed = %d\n", k, iterations_skipped, iterations_processed);
    printf("Finished test_continue_unreachable.\n\n");
}


int main() {
    test_break_unreachable();
    test_continue_unreachable();
    return 0;
}