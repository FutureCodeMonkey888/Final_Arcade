import ast
from pathlib import Path
import random
from scores import display_score, save_score

ART_FILE = Path(__file__).with_name("hangedman.txt")
WORDS_FILE = Path(__file__).with_name("hangman_words.txt")
MAX_GUESSES = 6


def load_hanged_man():
    """load the drawing stages shown as the player misses guesses."""
    text = ART_FILE.read_text(encoding="utf-8")
    return [stage.strip("\n") for stage in text.split("===TIMMY===")]


def load_words():
    """parse and validate the hangman word list."""
    text = WORDS_FILE.read_text(encoding="utf-8")
    words = ast.literal_eval(text) #need to add this after bugfixing, without it n/ also known as newline characters appear in our code causing bugs
    if not isinstance(words, list):
        raise ValueError("hangman words failed to load") #checks if the word is in the list then proceeds
    return words

def hangman_setup():
    """choose a word and initialize the player's board and drawing."""
    words = load_words()
    word = random.choice(words).lower()
    timmy = load_hanged_man()
    p1name = input("Enter your name: ").strip()
    dashes = ["_" for _ in word]
    return p1name, word, timmy, dashes


def hangman_game():
    """run hangman and score the guesses left when the game ends."""
    p1name, word, timmy, dashes = hangman_setup() # get values from previous function
    print(f"Hello {p1name}, I'm timmy the hanged man. You have {MAX_GUESSES} guesses.")
    print(timmy[0])
    wrong_guesses = 0
    guessed_letters = set() #set to get guesses unique 

    while wrong_guesses < MAX_GUESSES and "_" in dashes:
        print(" ".join(dashes))
        guess = input("Guess a letter: ").strip().lower()
        if len(guess) != 1 or not guess.isalpha(): #isalpha is used to check if the input is a letter
            print("Please enter one letter.")
            continue
        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue
        guessed_letters.add(guess)
        if guess in word:
            for index, letter in enumerate(word):
                if letter == guess:
                    dashes[index] = guess
            print(f"Good guess! {guess} is in the word.")
        else:
            wrong_guesses += 1
            print(f"Sorry, {guess} is not in the word.")
            print(timmy[wrong_guesses])

    print(" ".join(dashes))

    if "_" not in dashes:
        
        print(f"You saved timmy, {p1name}! The word was {word}.")
    else:
        print(f"R.I.P timmy, {p1name}. The word was {word}.")

    remaining_guesses = MAX_GUESSES - wrong_guesses
    save_score("hangman", p1name, remaining_guesses)
    display_score("hangman", p1name)

