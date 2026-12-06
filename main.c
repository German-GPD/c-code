#include <stdio.h>

int main() {

    const float PI = 3.14;

    float diameter;
    float radius;
    float circ;
    float area;

    printf("Enter the diameter: ");
    scanf("%f", &diameter);

    printf("Enter the radius: ");
    scanf("%f", &radius);

    circ = PI * radius * radius;
    area = diameter * radius;

    printf("The area of the circle is: %.2f", area);

    return 0;


}