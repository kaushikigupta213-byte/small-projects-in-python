print("Welcome User to our interesting Game.\n\n")
print("\t\t\t!!!!THE PERFECT GUESS!!!!\n\n")

from random import randint
number = randint(1,100)

user = -1
guess = 1

while(user != number):

    user = int(input("Guess a number: "))

    if(user < number):
        print("Higher number please!!")
        guess += 1

    elif(user > number):
        print("Lower number please!!")
        guess +=1

    else:
        print("\n\n\t\t\t!!!!Congratulations!!!!\n\n")
        print(f"you guess the correct number {number} in {guess} guesses\n\n")

print("If you like it then please play it again!!")