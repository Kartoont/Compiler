#include <stdio.h>

struct ListNode {
    int val;
    struct ListNode *next;

    char name[2];
};

int main() {
    struct ListNode actual_head;
    struct ListNode *head;
    head = &actual_head;

    head->val = 1;
    head->name[0] = 'A';
    head->name[1] = 'B';

    struct ListNode actual_second;
    struct ListNode *second;
    second = &actual_second; // If we comment this line, the code shouldn't not compile, but it does and prints 4.
    actual_second.val = 2;
    head->next = second;
    second->name[0] = 'C';
    second->name[1] = 'D';

    struct ListNode *third;
    struct ListNode actual_third;

    third = &actual_third; // If we comment this line, the code shouldn't not compile, but it does and prints 4.
    actual_third.val = 3;
    second->next = third;
    third->name[0] = 'E';
    third->name[1] = 'F';


    printf("First node value: %d\n", head->val);
    printf("Second node value: %d\n", second->val);
    printf("First node name: %s\n", head->name);
    printf("Second node name: %s\n", second->name);

    return 0;
}
