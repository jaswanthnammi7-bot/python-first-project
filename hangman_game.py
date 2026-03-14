import random
import hangman_stages
from wsgiref.util import guess_scheme

word_list=["apple","banana","potato"]
chosen_word=random.choice(word_list)
print(chosen_word)
display=[]
for i in range(len(chosen_word)):#0 1 2 3 4 5 #apple
    display += '_'
print(display)
game_over=False
lives =5
while not game_over:
   guessed_letter=input("guess a letter: ").lower() #x   _ _ _ _ _ _
   for position in range(len(chosen_word)): #0 1 2 3 4
    letter = chosen_word[position]
    if letter==guessed_letter: #p == x
     display[position] = guessed_letter
     print(display)

    if guessed_letter not in chosen_word:
        lives -= 1
        if lives == 0:
         game_over = True
        print("you lose!!")
        if '_' not in display:
                   game_over=True
                   print("you win!!")
                   print(hangman_stages.stages[lives])

