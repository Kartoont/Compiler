enum Flags { F0, F1 = 5, F2, F3 = 2, F4 };

int main() {
    int sum = F0 + F2 + F4;
    printf("Sum: %d\n", sum);
    return 0;
}