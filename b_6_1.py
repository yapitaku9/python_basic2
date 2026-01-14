import random

class Dice:

    def __init__(self, side, try_number):
        self.side = side
        self.try_number = try_number
        self.result = []

    def dice_challenge(self):
        for n in range(self.try_number):
            get_number = random.randint(1, self.side)
            self.result.append(get_number)

        print(self.result)

side = int(input("サイコロの面の数は？"))
try_number = int(input("何回振りますか？"))

dice = Dice(side, try_number)

dice.dice_challenge()
