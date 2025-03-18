int main() {
    int a = 5;
    int b = 6;

    int* a_ptr = &a;
    b = (*a_ptr) + b;
}

