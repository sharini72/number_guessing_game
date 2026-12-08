
import random
print("NUMBER GUESSING GAME!")

print("Easy")
print("Hard")
choice=input("Enter the level(Easy or Hard):")

if choice == "easy":
      random_num = random.randint(1,50)
      print("Enter a number between 0 to 50")

      guess = 0
      count = 0

      while random_num != guess:
          guess = int(input("Guess a number:"))
          count+= 1

          if guess == random_num:
              
             print("Your guess is right!")
          elif guess > random_num:
             print("Think lower")
          elif guess < random_num:
             print("Think higher")
          else:
             print("Wrong guess!")
             
      print("Total attempts:", count)

elif choice == "hard":
      random_num = random.randint(1, 500)
      print("Enter a number between 0 to 500")

      guess = 0
      count = 0

      while random_num != guess:
          guess = int(input("Guess a number:"))
          count+= 1

          if guess == random_num:
              print("Your guess is right!")
          elif guess > random_num:
              print("Think lower")
          elif guess < random_num:
              print("Think higher")
          else:
              print("Wrong guess!")
              
      print("Total attempts:", count)

else:
    print("Invalid input")
