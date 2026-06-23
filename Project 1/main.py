'''  1 = rock
     0 = paper 
     -1 = scissor '''


import random 

computer = random.choice([-1,0,1])
youstr = input("Enter your choice:")

youDict = {"r":1,"p":0,"s":-1}
ReverseDict = {1:"Rock",0:"Paper",-1:"Scissor"}

you = youDict[youstr]

print(f"You chose  {ReverseDict[you]}\n Computer chose  {ReverseDict[computer]} ")

if(computer == you):
    print("it's a Draw")

else:
    if(computer == 1 and you == 0):
        print("You Win!")

    elif(computer == 1 and you == -1):
        print("You lose!")

    elif(computer == 0 and you == -1):
        print("You win!")

    elif(computer == 0 and you == 1):
        print("You lose!")

    elif(computer == -1 and you == 1):
        print("You win!")

    elif(computer == -1 and you == 0):
        print("You lose!")

    else:
        print("Something went wrong !")

    


