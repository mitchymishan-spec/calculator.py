import random 
while True:
    options=("rock","paper","scissors")
    player=input("enter a choice(rock,paper,scissors)")
    computer= random.choice(options)

    print(f"player:{player}")
    print(f"computer:{computer}")

    if player==computer:
        print("tie")   
    elif player== "paper" and computer=="rock":
        print("you win")  
    elif player=="rock" and computer=="paper":
        print("you loose")
    elif player=="scissors" and computer=="paper":
        print("you win")
    else:
        print("computer wins")

