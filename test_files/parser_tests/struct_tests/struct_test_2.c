#include <stdio.h>

struct Rectangle {
    int width;
    int height;
};

int main() {
    struct Rectangle rects[3];

    // Initialize array of rectangles
    for (int i = 0; i < 3; i++) {
        rects[i].width = i + 1;
        rects[i].height = (i + 1) * 2;
    }

    // Print rectangle areas
    for (int i = 0; i < 3; i++) {
        int area = rects[i].width * rects[i].height;
        printf("Rectangle %d area: %d\n", i, area);
    }

    return 0;
}