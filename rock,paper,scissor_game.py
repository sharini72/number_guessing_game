import random

def computer_choice():
    return random.choice(['rock','paper','scissor'])

def game(player, computer):
    if (player == computer):
        print("the game is Tie!")
    elif(player == 'rock' and computer =='paper') or (player =='scissor' and computer =='rock')or (player=='paper' and computer=='scissor'):
        print("Computer wins")
    else :
        print("player wins")

player = input("Enter rock,paper or scissor: ").lower()
computer = computer_choice()
print("Computer choice:",computer)
game(player,computer)

    
