#include <stdio.h>

int main() {

    int num_0, num_1, action;

    printf("Enter ur 1st number: ");
    scanf("%d", &num_0);

    printf("Enter ur 2nd number: ");
    scanf("%d", &num_1);

    printf("---ACTIONS---"
           "0 -> +"
           "1 -> -"
           "2 -> *"
           "3 -> /");

    printf("Enter ur action: ");
    scanf("%d", &action);

        if (action == 0) {

            printf("%d\n", num_0 + num_1);

        } else if (action == 1) {

            printf("%d\n", num_0 - num_1);

        } else if (action == 2) {

            printf("%d\n", num_0 * num_1);

        } else if (action == 3) {

            printf("%d\n", num_0 / num_1);

        } else {

            printf("Invalid action\n");

                return 0;
        }


}