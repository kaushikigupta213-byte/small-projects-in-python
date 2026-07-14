import random
computer = random.choice([1,2,3])
yourchoice = input("Enter your choice:\n")
youdict = {
    "rock":1,
    "paper":2,
    "scissor":3
}
computerdict = {
    1:"rock",
    2:"paper",
    3:"scissor"
}
you = youdict[yourchoice]
print(f"you choose {yourchoice}")
print(f"computer chooses {computerdict[computer]}")
if(computer == 1 and you == 2):
    print("You Win !!")
elif(computer == 1 and you == 3):
    print("Computers Win !!")
elif(computer == 2 and you == 1):
    print("Computers Win !!")
elif(computer == 2 and you == 3):
    print("You Win !!")
elif(computer == 3 and you == 1):
    print("You Win !!")
elif(computer == 3 and you == 2):
    print("Computers Win !!")
elif(computer == you):
    print("Its a Draw !!")
else:
    print("Something went wrongXX")