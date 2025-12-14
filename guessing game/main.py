#guessing game

secret_word = "nischala"
guess = ""
guess_count = 0
guess_limit = 5
out_of_guesses = False
print("Total Guesses = 5")
while guess != secret_word and not out_of_guesses:
    if guess_count < guess_limit :
        guess = input("Enter your guess : ")
        guess_count = guess_count+1
    else:
        out_of_guesses = True
if out_of_guesses:
    print("Out of guesses, You Lose !!!")
else:
    print("You win !!!")
