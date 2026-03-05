import random
from resources import rock ,paper, scissors
a = int(input("Your chance: 1. rock \n 2. paper \n 3. scissors"))
print("Your choice:")
if a==1:
    print(rock)
elif a==2:
    print(paper)
else :
    print(scissors)

b = random.randint(1,3)
print("Computer's choice")
if b==1:
    print(rock)
elif b==2:
    print(paper)
else :
    print(scissors)


if a==b:
    print("Draw")
elif a==1 and b==3:
    print("You won")
elif a==2 and b==1:
    print("You won")
elif a==3 and b==2:
    print("You won")
else:
    print("Computer won")


