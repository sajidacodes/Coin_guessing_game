# Coin Guessing Game - Python

## Description
This is a simple coin guessing game where the user can choose to toss a coin 
using two methods: random.random() or random.randint(). The player guesses 
whether the coin will land on "Heads" or "Tails", and the program tells the 
result and whether the user guessed correctly.

## How it works
1. The program generates a coin toss using two methods:
   - *Method 1:* random.random() generates a number between 0 and 1.
     - If the number is >= 0.5, the result is "Tails", otherwise "Heads".
   - *Method 2:* random.randint(1,2) generates either 1 or 2.
     - If the number is 1, the result is "Tails", otherwise "Heads".

2. The user is asked to choose the method (1 or 2).

3. The user inputs their guess: "Heads" or "Tails".

4. The program checks if the guess is valid. If not, it asks to choose a valid entry.

5. The program compares the user's guess with the coin toss result:
   - If the guess matches the result, it prints "Correct Guess!".
   - If the guess does not match, it prints "Sorry, you lost!".

6. Finally, the program prints the computer's coin toss result.

## Notes
- The game handles invalid entries for both the method choice and the guess.
- The code is organized to avoid repetition and is easy to read.