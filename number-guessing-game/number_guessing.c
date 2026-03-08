#include <stdio.h>
#include <stdlib.h>
#include <time.h>
int main() {
    srand(time(0));
    int secretNumber = rand() % 100 + 1;
    int guess;
    int attempts = 0;
    int maxAttempts = 7;
    printf("============================\n");
    printf("  Welcome to Guess the Number!\n");
    printf("============================\n");
    printf("I'm thinking of a number between 1 and 100.\n");
    printf("You have %d attempts. Good luck!\n\n", maxAttempts);
    while (attempts < maxAttempts) {
        printf("Attempt %d/%d - Enter your guess: ", attempts + 1, maxAttempts);
        scanf("%d", &guess);
        attempts++;

        if (guess < secretNumber) {
            printf("Too low! Try higher.\n\n");
        } else if (guess > secretNumber) {
            printf("Too high! Try lower.\n\n");
        } else {
            printf("\nCongratulations! You guessed it in %d attempts!\n", attempts);
            printf("The number was: %d\n", secretNumber);
            return 0;
        }

        printf("Remaining attempts: %d\n\n", maxAttempts - attempts);
    }
    printf("Game Over! You ran out of attempts.\n");
    printf("The secret number was: %d\n", secretNumber);

    return 0;
}