#My first oop project
#day 1-12
import random
class Weapon():
    def __init__(self,name,damage,ability):
        self.name = name
        self.damage = damage
        self.ability = ability
class Player():
    def __init__(self,name,health):
        self.name  = name
        self.health = health
        self.weapons = {}
    def add_weapon(self,weapon):
        self.weapons[weapon.name] = weapon
    def player_weapon(self):
        Choice = input(f"""Choose: {list(self.weapons.keys())}
""")
        if Choice in self.weapons.keys():
            return Choice
        else:
            print("Choose a valid weapon.")
            return self.player_weapon()
    def com_weapon(self):
        Choice = random.choice(list(self.weapons.keys()))
        return Choice
    def attack(self,Choice):
        if self.weapons[Choice].ability == "crit":
            rand = random.randint(1,5)
            if rand == 5:
                print("""It was a critical hit!!""")
                return False,self.weapons[Choice].damage*2,self.weapons[Choice].name
            else:
                return False,self.weapons[Choice].damage,self.weapons[Choice].name
        if self.weapons[Choice].ability == "stun":
            rand = random.randint(1,4)
            if rand == 4:
                print("""That was heavy-->STUNNED!!""")
                return True,self.weapons[Choice].damage,self.weapons[Choice].name
            else:
                return False,self.weapons[Choice].damage,self.weapons[Choice].name
        if self.weapons[Choice].ability == "range":
            rand = random.randint(1,5)
            if rand ==5:
                print("""Bullseye!!""")
                return False,self.weapons[Choice].damage*3,self.weapons[Choice].name
            else:
                return False,self.weapons[Choice].damage,self.weapons[Choice].name
    def take_damage(self,amount):
        self.health -= amount
    def is_alive(self):
        return self.health > 0
    def play_game(self,opponent,weapon):
        print(self.name,"attacks",opponent.name)
        stun,damage,weapon = self.attack(weapon)
        print(weapon,"dealt", damage,"damage")
        opponent.take_damage(damage)
        if opponent.is_alive():
            print(f"""{opponent.name} hp left: {opponent.health}
""")
            if stun == True:
                return "stun"
        if not opponent.is_alive():
            print(opponent.name,"has been eleminated by:",self.name)
            print("Rounds played:",round_number)
            return True
sword = Weapon("sword",15,"crit")
hammer = Weapon("hammer",13,"stun")
bow = Weapon("bow",10,"range")
knife = Weapon("knife",15,"crit")
mace = Weapon("mace",14,"stun")
trident = Weapon("trident",9,"range")
player1 = Player("Dishan",100)
player2 = Player("Goblin",100)
player1.add_weapon(sword)
player1.add_weapon(bow)
player1.add_weapon(hammer)
player2.add_weapon(knife)
player2.add_weapon(trident)
player2.add_weapon(mace)
round_number = 0
chance = random.randint(1,2)
while player1.is_alive() and player2.is_alive():
    round_number += 1
    if chance == 1:
        print(f"""{player1.name}'s turn""")
        weapon1 = player1.player_weapon()
        play1 = player1.play_game(player2,weapon1)
        if play1 == True:
            break
        if play1 == "stun":
            continue
        print(f"""{player2.name}'s turn""")
        weapon2 = player2.com_weapon()
        play2 = player2.play_game(player1,weapon2)
        if play2 == True:
            break
        if play1 == "stun":
            chance = 2
    elif chance == 2:
        print(f"""{player2.name}'s turn""")
        weapon2 = player2.com_weapon()
        play2 = player2.play_game(player1,weapon2)
        if play2 == True:
            break
        if play2 == "stun":
            continue
        print(f"""{player1.name}'s turn""")
        weapon1 = player1.player_weapon()
        play1 = player1.play_game(player2,weapon1)
        if play1 == True:
            break
        if play1 == "stun":
            chance = 1