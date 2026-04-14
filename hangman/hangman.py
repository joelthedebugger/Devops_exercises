class Hangman:
    def __init__(self, word: str) -> None:
        self.word_to_guess = word   # das geheime Wort
        self.guesses = []         # noch keine Buchstaben geraten
        self.incorrect_guesses = [] # noch keine Fehler
        self.phase = "setup"      # Phasen: start, playing, won, lost