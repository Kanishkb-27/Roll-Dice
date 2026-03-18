import random
def roll_dice():
    num=[1,2,3,4,5,6]
    result=random.choice(num)
    p=num.count(6)/len(num)
    print("Probability of rolling a 6 is",p)
    if result==6:
        print("You rolled six! You can start the game")
    else:
        print("Roll again. Best of luck!")
roll_dice()