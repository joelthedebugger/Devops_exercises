class Hangman:
    def __init__(self, word: str) -> None:
        self.word_to_guess = word   # das geheime Wort
        self.guesses = []         # noch keine Buchstaben geraten
        self.incorrect_guesses = [] # noch keine Fehler
        self.phase = "setup"      # Phasen: start, playing, won, lost

    def guess_letter(self, letter: str) -> None:
        self.phase = "running"  # game starts with first guess
        self.guesses.append(letter)
        if letter not in self.word_to_guess:
            self.incorrect_guesses.append(letter)
        # Check win condition
        if all(l in self.guesses for l in self.word_to_guess):
            self.phase = "won"
        # Check loss condition
        if len(self.incorrect_guesses) >= 8:
            self.phase = "lost"

    def print_state(self) -> None:
        # Show word with blanks
        display = ' '.join([l if l in self.guesses else '_' for l in self.word_to_guess])
        print(display)
    
        # Show wrong guesses
        print(f"wrong letters: {', '.join(self.incorrect_guesses)}")

        # Show remaining attempts
        print(f"remaining attempts: {8 - len(self.incorrect_guesses)}")

if __name__ == "__main__":
    word = input("Enter a word to guess: ")
    game = Hangman(word)
    
    while game.phase == "setup" or game.phase == "running":
        game.print_state()
        letter = input("Guess a letter: ")
        game.guess_letter(letter)
    
    game.print_state()
    if game.phase == "won":
        print("You won! 🎉")
    else:
        print(f"You lost! The word was: {game.word_to_guess}")
