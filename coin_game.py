import random
com_guess1 = random.random()
if com_guess1 >=0.5:
  com_choosing1 = "Heads"
else:
  com_choosing1 = "Tails"
com_guess2 = random.randint(1, 2)
if com_guess2 == 1:
  com_choosing2 = "Heads"
else:
  com_choosing2 = "Tails"

print("Welcome to the Coin Guessing Game! ")
print("choose a method to toss the coin:")
print("1. Using random.random()")
print("2. Using random.randint()")
user_choosing = int(input("Enter your choice (1 or 2)\n"))
if user_choosing in [1, 2]:
  user_guess = input("Enter your Guess ( Heads or Tails)\n").capitalize()
  if user_guess not in ["Heads", "Tails"]:
    print ("Incorrect entry, please choose Heads or Tails")
  else:
    result = com_choosing1 if user_choosing==1 else  com_choosing2
    if user_guess == result:
      print("Correct Guess!")
    else:
      print("Sorry, you lost!")
      print(f"The computer's coin toss result was {result}")
else:
  print("Incorrect entry, please choose 1 or 2")