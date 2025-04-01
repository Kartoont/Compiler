#include <stdio.h>

#define PI 3.14159265359

int main()
{

	int radius = 21;
	int area;

	// Using macros to calculate area of circle
	area = PI * radius * radius;

	printf("Area of Circle of radius %d: %d", radius, area);

	return 0;
}
