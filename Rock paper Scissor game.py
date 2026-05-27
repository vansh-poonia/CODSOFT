import random

print ("Rock Paper Scissors")

choices = ["rock", "paper", "scissors"]

user = input("Enter rock, paper or scissors:")
computer = random.choice(choices)
print ("Computer chose:", computer)
if user == computer:
    print ("Match Draw")
elif user == "rock" and computer == "scissors":
    print ("You Win")
elif user == "paper" and computer == "rock":
    print ("You win")
elif user == "scissors" and computer == "paper":
    print ("You Win")

else:
    print ("Computer Wins")