int main() {

const int x = 98362;

const int* x_ptr = &x;

const int** p = &x_ptr;
const int* z = &x;

const float a = 856.25668;
const float* a_ptr = &a;

}


#include <stdio.h>

int main(){
    char s[10] = "stringhe";

    s[0] = 'a';



    s[1] = 101;

    printf("%s", s);

    char* str = "string he";
    printf("%s", str);
    return 0;
}