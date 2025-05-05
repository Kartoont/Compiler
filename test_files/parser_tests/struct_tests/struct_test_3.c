#include <stdio.h>

struct ListNode {
    int val;
    struct ListNode *next;
};

int main() {
    struct ListNode actual_head;
    struct ListNode *head;
    head = &actual_head;

    head->val = 1;

    struct ListNode actual_second;
    struct ListNode *second;
    second = &actual_second; // If we comment this line, the code shouldn't not compile, but it does and prints 4.
    actual_second.val = 2;
    head->next = second;

    printf("First node value: %d\n", head->val);
    printf("Second node value: %d\n", second->val);

    return 0;
}
