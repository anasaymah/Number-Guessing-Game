import random
print("🎲 Welcome To the Number Guessing Game!")
secret_number = random.randint(1,100)
attempts = 0
while True:
   guess = input("Guess the number between 1 and 100: ")
   guess = int(guess)
   attempts +=1
   if guess == secret_number:
       print(f"🎉 Correct you guessed the number in {attempts} Tries")

   elif guess > secret_number:
       print("⬆️⬆ too high ! try again")

   else:
       print("⬇️️⬇ too low ! try again ")
