import random            
import Hangman

words = ["watch", "kind", "python", "friend", "computer", "paper", "bench", "apple", "sweets", "tree", "keyword", "copy", "break", "banana", "happy", "game", "stick", "google", "class", "mango", "room", "crazy", "english", "laptop", "guess", "cake", "milk", "chocolate"]      

chosen_word = random.choice(words) 

attempts = 6                              
guessed_letter = []                   
display = ["_"] * len(chosen_word)         


print("  🎯 Welcome to Hangman Game!🎯 ")
print("----------------------------------")
print("• Guess the secret word, one letter at a time.")
print("• You have 6 wrong guesses before the game ends.")
print("• If you guess wrong, The Hangman gets closer to the end!")
print("• If you guess all letters, you win!")
print("Let's start the game!")

while attempts > 0 and "_" in display:           
        
    print("\nWord:"," ".join(display))
    guess = input("Enter a letter: ").lower()         
    
    if len(guess) != 1 or not guess.isalpha():        
        print("Invalid input! Please enter a single letter.")
        continue

    if guess in guessed_letter:
        print("You already guessed that letter. Please try again!")
        continue
    
    guessed_letter.append(guess)

    if guess in chosen_word:
        print("Good guess!")
        for i in range(len(chosen_word)):              
            if chosen_word[i] == guess:             
               display[i] = guess                   
    else:
        print("Wrong guess!")
        attempts -= 1                                  
        print("You have",attempts,"attempts left")
        print(Hangman.stages[attempts])
    

if "_" not in display:                   
    print("\n🎉 Congratulations!!! You won the game.\nThe word is:", chosen_word)
else:
    print("\n💀 Game over! You lose the game.\nThe word was:", chosen_word) 