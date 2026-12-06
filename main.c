
#include <stdio.h>

int main() {

    const float PI = 3.14159;

    float diameter;
    float radius;
    float circ;
    float area;

    printf("Enter the diameter: ");

    if (scanf("%f", &diameter) != 1 || diameter <= 0) {
        printf("Invalid diameter\n");
        return 1;
    }

    radius = diameter / 2;

    circ = 2 * PI * radius;
    area = PI * radius * radius;

    printf("The circumference of the circle is: %.2f\n", circ);
    printf("The area of the circle is: %.2f\n", area);

    return 0;
}
