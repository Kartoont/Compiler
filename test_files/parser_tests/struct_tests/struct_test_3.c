#include <stdio.h>

struct ListNode {
    int val;
    struct ListNode *next;
};

int main() {
    ListNode *head;
    head.val = 1;
    head.next = NULL;

    ListNode *second;
    second.val = 2;
    second.next = NULL;
    head.next = second;

    printf("First node value: %d\n", head.val);
    printf("Second node value: %d\n", head.next->val);

    return 0;
}
