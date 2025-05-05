#include <stdio.h>

// Test file for nested structs
struct Address {
    char street[50];
    int house_number;
    int zip_code;
};

struct Person {
    char name[50];
    int age;
    struct Address address; // Nested struct
};

int main() {
    struct Person person;

    // Initialize person details
    person.age = 30;
    person.address.house_number = 42;
    person.address.zip_code = 12345;

    printf("Person age: %d\n", person.age);
    printf("Person house number: %d\n", person.address.house_number);
    printf("Person zip code: %d\n", person.address.zip_code);

    return 0;
}