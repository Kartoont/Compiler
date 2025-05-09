#include <stdio.h>

struct ListNode {
    int val;
    struct ListNode *next;
    char name[4];
};

int main() {
    struct ListNode actual_head;
    actual_head.name[0] = 'h';
    actual_head.name[1] = 'e';
    actual_head.name[2] = 'a';
    actual_head.name[3] = 'd';
    struct ListNode *head;
    head = &actual_head;

    head->val = 1;

    struct ListNode actual_second;
    actual_second.name[0] = 's';
    actual_second.name[1] = 'e';
    actual_second.name[2] = 'c';
    actual_second.name[3] = 'o';
    struct ListNode *second;
    second = &actual_second;
    actual_second.val = 2;
    head->next = second;

    printf("Second node name: %s\n", second->name);
    printf("First node name: %s\n", head->name);
    printf("First node value: %d\n", head->val);
    printf("Second node value: %d\n", second->val);

    return 0;
}
