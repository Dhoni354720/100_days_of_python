import random
import hangman_words
from hangman_words import word_list
from hangman_words import stages

rand_word = random.choice(word_list)
# print(rand_word)



hidden = "_ "*len(rand_word)
print(f'word to guess {hidden}')

correct_letter = []
game_over = False

lives = 6

while not game_over:

    print(f'===================={lives}/6 Lives LEFT =====================')
    guess = input("Guess: ").lower()
    if guess in correct_letter:
        print(f"You've already guessed {guess}")

    display = ""

    for letter in rand_word:
        if letter == guess:
            display += guess
            correct_letter.append(guess)

        elif letter in correct_letter:
                display += letter

        else :
            display += "_ "

    print(display)

    if guess not in rand_word:
        lives -= 1
        print(f"You guess {guess}, that's not in the word. You lose a life")
        if lives == 0:
            game_over = True
            print("************You loose**********")
            print(f"correct word was {rand_word}")

    if "_ " not in display:
        game_over = True
        print("**************You win.****************")
            

    print(stages[lives])




