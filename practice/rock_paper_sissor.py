import random 

score = 0
while True:
    choices = ["rock" , "paper" , "sisor"]
    com_choice = random.choice(choices)

    user = input("chose your option (rock , paper , sisor)").lower()
    if user not in choices:
        print("invslid choice")
        continue
    if user ==  com_choice.lower():
        print("its a draw")
    elif (user == "rock" and com_choice.lower() == "sisor") or (user == "paper" and com_choice.lower() == "rock") or (user == "sisor" and com_choice.lower() == "rock"):
        print("you win !!")
        score += 1
    else:
        print("opps ! you lose !!")

    resume = input("do you want to play again yes = 'y' ")
    if resume.lower() != "y":
        break

print(f"your score is {score}")