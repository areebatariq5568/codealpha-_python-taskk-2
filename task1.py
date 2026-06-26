import random
def play_hangman():
    word_list = ["python", "codealpha", "probability", "algorithm", "pakistan"]
    target_word = random.choice(word_list).upper()
    
    guessed_letters = []
    incorrect_guesses = 0
    max_guesses = 6
    
    print("Welcome to Terminal Hangman!")
    print("Can you guess the word before you run out of attempts?")
    
    while incorrect_guesses < max_guesses:
        display_word = ""
        for letter in target_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "
                
        print(f"\nCurrent word: {display_word}")
        print(f"Attempts remaining: {max_guesses - incorrect_guesses}")
        
        if "_" not in display_word:
            print(f"\nCongratulations! You correctly guessed '{target_word}'.")
            return 
            
        guess = input("Enter a single letter: ").upper()
        
        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input. Please enter exactly one letter.")
            continue
            
        if guess in guessed_letters:
            print("You already guessed that letter. Try another one.")
            continue
            
        guessed_letters.append(guess)
        
        if guess in target_word:
            print("Correct guess!")
        else:
            print("Incorrect guess!")
            incorrect_guesses += 1
            
    print(f"\nGame Over! You've used all 6 attempts. The word was '{target_word}'.")

if __name__ == "__main__":
    play_hangman()