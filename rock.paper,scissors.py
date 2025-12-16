import random
while True :
    user = input("Enter rock,paper or scissors-")
    p = ["rock","paper","scissors"]
    computer = random.choice(p)
    print("You chose ",user,"Computer chose",computer)
    if user == computer:
        print("Both players selected ",user,"It is a tie!")
    elif user == "rock":
        if computer == "scissors":
            print("You win")
        else:
            print("you loose")        
    elif user == "paper":
        if computer == "rock":
            print("You win")
        else:
            print("you loose")
    elif user == "scissors":
        if computer == "paper":
            print("You win")
        else:
            print("you loose")        
    play_again = input("Play again yes or no?")        
    if play_again != "yes":
        break