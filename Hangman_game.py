
import random

def hangman_game():
    words = ["python", "internship", "codealpha", "programming", "developer"]
    chosen_word = random.choice(words)
    guessed_letters = ['_'] * len(chosen_word)
    incorrect_guesses = 0
    max_incorrect_guesses = 6
    guessed_incorrectly_list = [] # To store letters guessed incorrectly

    print("Welcome to Hangman!")
    print(f"The word has {len(chosen_word)} letters.")
    print(" ".join(guessed_letters))

    while True:
        print("\n" + " ".join(guessed_letters))
        print(f"Incorrect guesses left: {max_incorrect_guesses - incorrect_guesses}")
        print(f"Incorrectly guessed letters: {', '.join(guessed_incorrectly_list)}")

        guess = input("Guess a letter: ").lower()

        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input. Please enter a single letter.")
            continue
        
        if guess in guessed_letters or guess in guessed_incorrectly_list:
            print(f"You already guessed '{guess}'. Try again.")
            continue

        # Check if the guessed letter is in the word
        if guess in chosen_word:
            print(f"Good guess! '{guess}' is in the word.")
            for i in range(len(chosen_word)):
                if chosen_word[i] == guess:
                    guessed_letters[i] = guess
        else:
            print(f"Sorry, '{guess}' is not in the word.")
            incorrect_guesses += 1
            guessed_incorrectly_list.append(guess)

        # Check for win condition
        if "_" not in guessed_letters:
            print("\n" + " ".join(guessed_letters))
            print("Congratulations! You guessed the word:")
            print(f"*** {chosen_word.upper()} ***")
            print("You won!")
            break

        # Check for lose condition
        if incorrect_guesses >= max_incorrect_guesses:
            print("\n" + " ".join(guessed_letters))
            print("Game Over! You ran out of guesses.")
            print(f"The word was: {chosen_word.upper()}")
            print("You lost!")
            break

# Call the game function to start
hangman_game()
