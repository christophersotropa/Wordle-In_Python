is_running = True
word = ['G','N','O','M','E']
final = ''.join(word)

print('======================')
print('Welcome to the Wordle')
print('======================')
print('_ _ _ _ _')

while is_running:
    attempts = 0
    made = ['_', '_', '_', '_', '_']
    # max attempts 6 #
    guess = input('Enter your guess: ')
    if attempts <= 6:
        if guess in word and guess.isalpha():
            index = word.index(guess)
            made[index] = guess
            print(''.join(made))
            attempts += 1
            print(f'Attempts: {attempts}')
        elif guess not in word:
            print('Wrong!')
            attempts += 1
            if guess is not guess.isalpha():
                print('Try again! Must be a word')
    elif attempts > 6:
        print('Out of attempts!', end=' ')
        print(f'The word was {final}')
