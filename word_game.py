import random

# Word bank
word_bank = ["python", "javascript", "java", "html", "css", "react"]
# random.choice method randomly selects a word from the word_bank list & assigns it to word variable
word = random.choice(word_bank)

guessedWord = ['_']* len(word)

attempts = 10

# Game loop
while attempts > 0:
    print(' \nCurrent word: ' + ' '.join(guessedWord))

    guess = input('Guess a letter: ').lower()

    if guess in word:
        for i in range (len(word)):
            if word[i] == guess:
                guessedWord[i] = guess
        print('Great guess!')
    else:
        attempts -= 1
        print('Wrong guess! attempts left: ' + str(attempts))
    if '_' not in guessedWord:
        print('Congratulations! You guessed the word: ' + word)
        break

if attempts == 0 and '_' in guessedWord:
    print('\nYou\'ve run out of attempts! The word was: ' + word)
    




