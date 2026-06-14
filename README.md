# Number Guessing Game

A simple command-line number guessing game built with Python. The player tries to guess a randomly generated number within a limited number of attempts. The game provides hints after each guess to help the player find the correct number.

## Features

* Random number generation
* Two difficulty levels:

  * Easy mode (10 attempts)
  * Hard mode (5 attempts)
* Hints indicating whether the guess is too high or too low
* Win and lose conditions
* ASCII art logo displayed at the start of the game

## Files

* `main.py` – Contains the game logic.
* `art.py` – Contains the ASCII art logo used in the game.

## Requirements

* Python 3.x

## How to Run

1. Clone the repository:

```bash
git clone https://github.com/yourusername/Number-Guessing-Game.git
```

2. Move to the project directory:

```bash
cd Number-Guessing-Game
```

3. Run the game:

```bash
python main.py
```

## Gameplay

1. The computer randomly selects a number between 1 and 100.
2. Choose a difficulty level:

   * Easy: 10 attempts
   * Hard: 5 attempts
3. Enter your guesses.
4. The game will tell you if your guess is too high or too low.
5. Continue guessing until you find the correct number or run out of attempts.

## Example

```text
Welcome to the Number Guessing Game!

easy or hard: easy
you have total 10 attempts.

your guess: 50
too low
you have 9 attempts left.

your guess: 75
too high
you have 8 attempts left.

your guess: 67
you got the correct guess
```

## Concepts Used

* Functions
* Conditional statements
* Loops
* Random module
* User input
* Variables and return values

## Author

Vishnu K V
