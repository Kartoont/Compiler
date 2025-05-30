#include <stdio.h>

void print(const char* str) {
    printf("%s\n", str);
}


int main() {
    print("Hello, World!");
    print("This is a test.");
    print("Goodbye!");

    return 0;
}

#include <stdio.h>

int sum (int a, int b) {
    return a + b;
}

int product (int a, int b) {
    return a * b;
}

int main(){

   int a = 4;

    int b = sum(a, 5);

    int c = product(a, b);

    printf("Sum: %d\n", b);
    printf("Product: %d\n", c);


    return 0;
}



#include <stdio.h>

int main(){

   int a[4] = {1, 2, 3, 4};

   //scanf
   for(int i = 0; i < 4; i++) {
       scanf("%d", &a[i]);
       printf("\n");
    }


    for(int i = 0; i < 4; i++) {
        printf("Element %d: %d\n", i, a[i]);
    }

    char c[4] = {'a', 'b', 'c', 'd'};

    //scanf
    for(int i = 0; i < 4; i++) {
        scanf(" %c", &c[i]);
    }

    for(int i = 0; i < 4; i++) {
        printf("Character %d: %c\n", i, c[i]);
    }
}


#include <stdio.h>

int main(){

    int k[2][2] = {{1, 2}, {3, 4}};

    for(int i = 0; i < 2; i++) {
        for(int j = 0; j < 2; j++) {
            printf("Element [%d][%d]: %d\n", i, j, k[i][j]);
        }
    }




    return 0;
}