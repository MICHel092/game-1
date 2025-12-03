import random

print("Welcome to Number Guessing Game")

def start_game():
    
    number = random.randint(1, 100)
    attempts = 0
    
    while True:
      guess = input("Pick a number between 1 and 100 :")
     
      if not guess.isdigit():
        print("Please enter a number!")
        continue

      guess = int(guess)
      attempts += 1

      if guess > number:
         print("Too High!")
    
      elif guess < number:
         print("Too Low!")

      elif guess == number:
         print("You are Correct!")
         break
     
      if attempts > 3:
         print("Sorry you ran out of chances!")
         break
      
while True:
   start_game()
   again = input("Want to try again? (y/n):")

   if again != "y":
      print("Thank you for playing!")
      break
   