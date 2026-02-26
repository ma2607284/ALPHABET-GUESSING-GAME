word_list = [
    "apple",
    "tiger",
    "india",
    "train",
    "green",
    "cricket"
]

hints = (
    "A crunchy red or green fruit",
    "A big striped wild cat",
    "Country famous for Taj Mahal",
    "Runs on railway tracks",
    "Color of grass",
    "Very popular sport in Pakistan"
)

stats = {
    "wins": 0,
    "losses": 0
}

print("Welcome to the Word Guesser Game!")

current_index = 0   
while True:

    
    if current_index >= len(word_list):
        current_index = 0

    secret_word = word_list[current_index]
    current_hint = hints[current_index]

    current_index += 1   

    correct_guesses = set()
    correct_guesses.add(secret_word[0])   
    correct_guesses.add(secret_word[-1])  

    attempts_left = 6
    turn = 1

    while attempts_left > 0:
        print("\n---------------------")
        print("Turn:", turn)
        print("Hint:", current_hint)
        print("Attempts left:", attempts_left)

        display = ""
        for letter in secret_word:
            if letter in correct_guesses:
                display += letter + " "
            else:
                display += "_ "

        print("Word:", display)

        # Check win
        win = True
        for letter in secret_word:
            if letter not in correct_guesses:
                win = False

        if win:
            print("Congratulations! You guessed the word:", secret_word)
            stats["wins"] += 1
            break

        guess = input("Guess a letter: ").lower()

        if len(guess) != 1:
            print("Enter only one letter.")
            continue

        if guess in correct_guesses:
            print("You already guessed that.")
        elif guess in secret_word:
            print("Correct!")
            correct_guesses.add(guess)
        else:
            print("Wrong!")
            attempts_left -= 1

        turn += 1

    if attempts_left == 0:
        print("Game Over! The word was:", secret_word)
        stats["losses"] += 1

    print("\nWins:", stats["wins"])
    print("Losses:", stats["losses"])

    again = input("Do you want to play again? (yes/no): ").lower()
    if again != "yes":
        print("Thank you for playing!")
        break