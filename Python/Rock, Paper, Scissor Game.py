
# This is a Rock, Paper and Scissor Game


import random

while True:
 choices = ["rock", "paper", "scissors"]
 computer = random.choice(choices)
 player = None
 while player not in choices:
  player = input("Rock, paper, or scissors?").lower()

 if player == computer:
   print("computer: " + computer)
   print("player: " + player)
   print("The game is a tie")

 elif player=="rock":
   print("computer: " + computer)
   print("player: " + player)

   if computer=="scissors":
     print("You win!")
   elif computer=="paper":
     print("You lose!")

 elif player=="paper":
    print("computer: " + computer)
    print("player: " + player)

    if computer=="rock":
       print("You win!")
    elif computer=="scissors":
       print("You lose!")

 elif player=="scissors":
    print("computer: " + computer)
    print("player: " + player)

    if computer=="paper":
       print("You win!")
    elif computer=="rock":
       print("You lose!")



 play_again=input("Do you want to play again(yes/no)?").lower()

 if play_again=="yes":
   print("Okay, lets go again!")

 else:
  break

print("Bye, have a nice day.")