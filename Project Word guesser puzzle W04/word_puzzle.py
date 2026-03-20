"""
Author : Onaimor Godspower
Program : Project Word Puzzle Game Complete
"""
# Additions to the game
# 1. The secret word is chosen randomly from a list of words
# 2. Option to play again after winning 

import random 

# Store list of possible secret words
word_list = ["python", "django", "react", "native", "javascript", "flutter"]

# If the user wants to keep playing
play_again = "yes"

# Main game to allow user play multiple rounds
while play_again.lower() == "yes":
    # Choose a random secret word
    secret_word = random.choice(word_list)
    
   
    guess_count = 0
    
   
    guess = ""
    
    # Welcome User to the Game
    print("\nWelcome to project word guesser!")
    
    # Create initial hint with underscores and spaces
    hint = ""
    for letter in secret_word:
        hint = hint + "_ "
    print(f"Your hint is: {hint}")
    
    # Keep looping until the user guesses correctly
    while guess != secret_word:
        # Ask user for a guess
        guess = input("What is your guess: ")
        
        guess_count = guess_count + 1
        
        # Check for guess length to be same as secret word
        if len(guess) != len(secret_word):
            print(f"Your guess must have {len(secret_word)} letters.")
        else:
            # If guess is wrong, provide hints
            if guess != secret_word:
                hint = ""
                
                # Go through each letter in the guess
                for i in range(len(guess)):
                    current_letter = guess[i]
                    
                    # Check if letter is in correct position
                    if current_letter == secret_word[i]:
                        hint = hint + current_letter.upper() + " "

                    # Check if current letter is in a different spot in secret word
                    elif current_letter in secret_word:
                        hint = hint + current_letter.lower() + " "
                        
                    else:
                        # If the letter is not in the secret word at all
                        hint = hint + "_ "
                
                # Show the hint to the user after the for loop completes
                print(f"Your hint is: {hint}")
    
    # Loop ends when the user guesses correctly
    print("Congratulations you guessed it!")
    print(f"It took you {guess_count} guesses.")
    
    # Ask if the user wants to play again
    play_again = input("\nWould you like to play again? (yes/no): ")

# Thank you message when done playing
print("Thanks for playing project word guesser!")