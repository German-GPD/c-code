#include <stdio.h>

int main() {

    int action;
    float num_0, num_1;

    printf("Enter ur 1st number: ");
    scanf("%f", &num_0);

    printf("Enter ur 2nd number: ");
    scanf("%f", &num_1);

    printf("---ACTIONS---\n"
       "0 -> +\n"
       "1 -> -\n"
       "2 -> *\n"
       "3 -> /\n");

    printf("Enter ur action: ");
    scanf("%d", &action);

        if (action == 0) {

            printf("%f\n", num_0 + num_1);

        } else if (action == 1) {

            printf("%f\n", num_0 - num_1);

        } else if (action == 2) {

            printf("%f\n", num_0 * num_1);

        } else if (action == 3) {

            printf("%f\n", num_0 / num_1);

        } else if (num_1 == 0) {

            printf("ERROR");

        } else {

            printf("Invalid action\n");

                return 0;
        }


}