
# 📘 Assignment: Hangman Game

## 🎯 Objective

Build a word-guessing game using Python strings, loops, conditionals, and user input. You will practice game state tracking and turn-based program design.

## 📝 Tasks

### 🛠️ Set Up the Game

#### Description
Choose a secret word and initialize the variables needed to track the player's progress.

#### Requirements
Completed program should:

- Define a list of at least five possible words.
- Randomly select one word from the list as the secret word.
- Track the letters already guessed and the number of incorrect guesses.
- Let the player make at most six incorrect guesses.

### 🛠️ Manage Player Guesses

#### Description
Create the main game loop that accepts letter guesses and updates the displayed word progress.

#### Requirements
Completed program should:

- Prompt the player to enter one letter for each guess.
- Accept only a single alphabetic character as a valid guess.
- Display the secret word with unguessed letters hidden, for example: `_ y t _ o n`.
- Display the player's previous guesses and remaining incorrect guesses after each turn.
- Inform the player when a letter has already been guessed.

### 🛠️ Finish the Game

#### Description
Determine when the player wins or loses and display a clear result.

#### Requirements
Completed program should:

- End immediately when every letter in the secret word has been guessed.
- End when the player reaches six incorrect guesses.
- Display a win message and the secret word when the player wins.
- Display a lose message and reveal the secret word when the player loses.
