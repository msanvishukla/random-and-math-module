import random
number = random.randint(10,20)
print("Guess the number between 10 and 20 until you get the correct guess")
while True :
    guess = int(input("Give me your best, Guess"))
    if number == guess:
        print("You win the game")
        print("The number was",number)
        break    
    else:
        print("Your guess is not correct,try again")