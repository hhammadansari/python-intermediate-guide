from random import randint

class Die:
    def __init__(self, sides = 6):
        self.sides = sides

    def roll_die(self):
        print(randint(1, self.sides))

dice = Die()
dice.roll_die()

mid_dice = Die(10)
mid_dice.roll_die()

big_dice = Die(20)
big_dice.roll_die()