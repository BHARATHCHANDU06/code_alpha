import random
words=["python","computer","program","college","coding"]
secret_word=random.choice(words)
guessed_word=["_"]*len(secret_word)
guessed_letters=[]
max_attempts=6
wrong_attempts=0
print("====WELCOME TO HANGMAN")
print("Guess the word one letter at a time.")
print("You have 6 wrong attempts.")
while wrong_attempts<max_attempts and "_" in guessed_word:
    print("Word:","".join(guessed_word))
    print("Guessed letters:",guessed_letters)
    print("Wrong attempts:",wrong_attempts,"/",max_attempts)
    letter=input("Enter a letter:").lower()
    if len(letter)!=1 or not letter.isalpha():
        print("Plese enter only one letter.")
        continue
    if letter in guessed_letters:
        print("You already guessed that letter.")
        continue
    guessed_letters.append(letter)
    if letter in secret_word:
        print("Correct Guess!")
        for i in range(len(secret_word)):
         if secret_word[i]==letter:
            guessed_word[i]=letter
        else:
            print("Wrong guest!")
            wrong_attempts+=1
if "_" not in guessed_word:
    print("CONGRATULATIONS")
    print("You guessed the word:",secret_word)
else:
    print("Game Over!")
    print("The correct word was:",secret_word)