#include <stdio.h>

typedef struct {
    float x;
    float y;
} Vector2D;

typedef struct {
    Vector2D position;
    Vector2D velocity;
} Particle;

int main() {
    Particle p;

    p.position.x = 1.0;
    p.position.y = 2.0;
    p.velocity.x = 0.5;
    p.velocity.y = -0.3;

    printf("Position: (%.1f, %.1f)\n", p.position.x, p.position.y);
    printf("Velocity: (%.1f, %.1f)\n", p.velocity.x, p.velocity.y);

    // Update position based on velocity
    p.position.x += p.velocity.x;
    p.position.y += p.velocity.y;

    printf("New Position: (%.1f, %.1f)\n", p.position.x, p.position.y);

    return 0;
}