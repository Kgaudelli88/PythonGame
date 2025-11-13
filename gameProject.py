# Base Character class
import random

class Character:

    def __init__(self, name, health, attack_power):

        self.name = name

        self.health = health

        self.attack_power = attack_power

        self.max_health = health  



    def attack(self, opponent):

        min_damage = int(self.attack_power * 0.8)
        max_damage = int(self.attack_power * 1.2)
        damage = random.randint(min_damage, max_damage)
        opponent.health -= damage

        print(f"{self.name} attacks {opponent.name} for {damage} damage!")

        if opponent.health <= 0:

            print(f"{opponent.name} has been defeated!")



    def display_stats(self):

        print(f"{self.name}'s Stats - Health: {self.health}/{self.max_health}, Attack Power: {self.attack_power}")



# Warrior class (inherits from Character)

class Warrior(Character):

    def __init__(self, name):

        super().__init__(name, health=140, attack_power=25)
    
    def special_ability(self, opponent):
        damage = self.attack_power * 2
        opponent.health -= damage
        print(f"{self.name} uses Shield Bash on {opponent.name} for {damage} damage!")
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")
    
    def berserker_rage(self, opponent):
        damage = int(self.attack_power * 2.5)
        self_damage = 10
        opponent.health -= damage
        self.health -= self_damage
        print(f"{self.name} enters a Berserker Rage, dealing {damage} damage to {opponent.name} but taking {self_damage} recoil damage!")
        print(f"{self.name}'s health: {self.health}/{self.max_health}")
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")
    
    def heal(self):
        heal_amount = 20
        self.health = min(self.health + heal_amount, self.max_health)
        print(f"{self.name} uses a health potion and heals for {heal_amount} HP! Current health: {self.health}/{self.max_health}")



# Mage class (inherits from Character)

class Mage(Character):

    def __init__(self, name):

        super().__init__(name, health=100, attack_power=35)
    
    def special_ability(self, opponent):
        damage = self.attack_power + 20
        opponent.health -= damage
        print(f"{self.name} casts Fireball on {opponent.name} for {damage} damage!")
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")
    
    def ice_storm(self, opponent):
        damage = self.attack_power + 15
        opponent.health -= damage
        print(f"{self.name} summons an Ice Storm, dealing {damage} damage to {opponent.name} and slowing them!")
        print(f"{opponent.name} is frozen in place!")
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")
    
    def heal(self):
        heal_amount = 25
        self.health = min(self.health + heal_amount, self.max_health)
        print(f"{self.name} casts Healing Spell and heals for {heal_amount} HP! Current health: {self.health}/{self.max_health}")



# EvilWizard class (inherits from Character)

class EvilWizard(Character):

    def __init__(self, name):

        super().__init__(name, health=150, attack_power=15)



    def regenerate(self):

        self.health += 5

        print(f"{self.name} regenerates 5 health! Current health: {self.health}")

    def attack(self, opponent):
        # Wizard attacks have extra randomness: crits, glancing blows, and lifesteal
        min_damage = int(self.attack_power * 0.8)
        max_damage = int(self.attack_power * 1.2)
        damage = random.randint(min_damage, max_damage)

        is_crit = random.random() < 0.10
        is_glancing = (not is_crit) and (random.random() < 0.10)

        if is_crit:
            damage = int(damage * 1.5)
        elif is_glancing:
            damage = max(0, int(damage * 0.5))

        opponent.health -= damage

        tag = " (CRITICAL!)" if is_crit else (" (glancing blow)" if is_glancing else "")
        print(f"{self.name} unleashes dark magic on {opponent.name} for {damage} damage!{tag}")

        # 20% chance to lifesteal a portion of damage dealt
        if damage > 0 and random.random() < 0.20:
            heal = max(1, damage // 3)
            prev = self.health
            self.health = min(self.health + heal, self.max_health)
            gained = self.health - prev
            if gained > 0:
                print(f"{self.name} drains {gained} health from {opponent.name}!")

        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")



# Create Archer class
class Archer(Character):
    def __init__(self, name):
        super().__init__(name, health=110, attack_power=30)
    
    def special_ability(self, opponent):
        damage = self.attack_power + 15
        opponent.health -= damage
        print(f"{self.name} fires a Piercing Arrow at {opponent.name} for {damage} damage!")
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")
    
    def multishot(self, opponent):
        hit_count = 3
        damage_per_hit = self.attack_power // 2
        total_damage = hit_count * damage_per_hit
        opponent.health -= total_damage
        print(f"{self.name} fires multiple arrows, hitting {opponent.name} {hit_count} times for {damage_per_hit} damage each!")
        print(f"Total damage: {total_damage}")
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")
    
    def heal(self):
        heal_amount = 20
        self.health = min(self.health + heal_amount, self.max_health)
        print(f"{self.name} uses a healing potion and recovers {heal_amount} HP! Current health: {self.health}/{self.max_health}")


# Create Paladin class
class Paladin(Character):
    def __init__(self, name):
        super().__init__(name, health=120, attack_power=20)
    
    def special_ability(self, opponent):
        damage = self.attack_power + 10
        opponent.health -= damage
        print(f"{self.name} uses Divine Smite on {opponent.name} for {damage} damage!")
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")
    
    def holy_shield(self):
        shield_amount = 25
        self.health = min(self.health + shield_amount, self.max_health)
        print(f"{self.name} raises a Holy Shield, gaining {shield_amount} temporary HP!")
        print(f"Current health: {self.health}/{self.max_health}")
    
    def heal(self):
        heal_amount = 30
        self.health = min(self.health + heal_amount, self.max_health)
        print(f"{self.name} uses Lay on Hands and heals for {heal_amount} HP! Current health: {self.health}/{self.max_health}")


class Rogue(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=28)
        self.stealthed = False
    
    def special_ability(self, opponent):
        damage = int(self.attack_power * (2.5 if self.stealthed else 1.8))
        if random.random() < 0.25:
            damage += self.attack_power
            crit_text = " (critical!)"
        else:
            crit_text = ""
        opponent.health -= damage
        print(f"{self.name} performs Backstab on {opponent.name} for {damage} damage{crit_text}!")
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")
        self.stealthed = False
    
    def vanish(self):
        self.stealthed = True
        print(f"{self.name} vanishes into the shadows. Next Backstab is empowered!")
    
    def heal(self):
        heal_amount = 22
        self.health = min(self.health + heal_amount, self.max_health)
        print(f"{self.name} drinks a tonic and heals {heal_amount} HP! Current health: {self.health}/{self.max_health}")


class Necromancer(Character):
    def __init__(self, name):
        super().__init__(name, health=110, attack_power=26)
        self.leech_turns = 0
    
    def attack(self, opponent):
        min_damage = int(self.attack_power * 0.8)
        max_damage = int(self.attack_power * 1.2)
        damage = random.randint(min_damage, max_damage)
        opponent.health -= damage
        print(f"{self.name} attacks {opponent.name} for {damage} damage!")
        if self.leech_turns > 0:
            healed = max(1, damage // 3)
            self.health = min(self.health + healed, self.max_health)
            print(f"{self.name} siphons {healed} health from the attack! ({self.health}/{self.max_health})")
            self.leech_turns -= 1
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")
    
    def special_ability(self, opponent):
        damage = self.attack_power + 10
        opponent.health -= damage
        heal = damage // 2
        self.health = min(self.health + heal, self.max_health)
        print(f"{self.name} drains life from {opponent.name} for {damage} damage and heals {heal}!")
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")
    
    def soul_leech(self):
        self.leech_turns = 3
        print(f"{self.name} invokes Soul Leech. Next {self.leech_turns} attacks heal you.")
    
    def heal(self):
        heal_amount = 20
        self.health = min(self.health + heal_amount, self.max_health)
        print(f"{self.name} reanimates vitality and heals {heal_amount} HP! Current health: {self.health}/{self.max_health}")


class Monk(Character):
    def __init__(self, name):
        super().__init__(name, health=115, attack_power=24)
        self.chi = 0
    
    def special_ability(self, opponent):
        hits = 2
        damage_per_hit = max(1, self.attack_power - 5)
        total = hits * damage_per_hit
        opponent.health -= total
        self.chi += 1
        print(f"{self.name} unleashes Flurry for {total} damage, gaining 1 Chi (Chi: {self.chi}).")
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")
    
    def finisher(self, opponent):
        base = self.attack_power
        bonus = self.chi * 10
        damage = base + bonus
        opponent.health -= damage
        print(f"{self.name} uses Finisher for {damage} damage! (Consumed {self.chi} Chi)")
        self.chi = 0
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")
    
    def heal(self):
        heal_amount = 22
        self.health = min(self.health + heal_amount, self.max_health)
        print(f"{self.name} meditates to heal {heal_amount} HP! Current health: {self.health}/{self.max_health}")


def create_character():
    print("Choose your character class:")
    print("1. Warrior")
    print("2. Mage")
    print("3. Archer")
    print("4. Paladin")
    print("5. Rogue")
    print("6. Necromancer")
    print("7. Monk")

    class_choice = input("Enter the number of your class choice: ")
    name = input("Enter your character's name: ")



    if class_choice == '1':

        return Warrior(name)

    elif class_choice == '2':

        return Mage(name)

    elif class_choice == '3':

        return Archer(name)

    elif class_choice == '4':
        return Paladin(name)
    elif class_choice == '5':
        return Rogue(name)
    elif class_choice == '6':
        return Necromancer(name)
    elif class_choice == '7':
        return Monk(name)
    else:
        print("Invalid choice. Defaulting to Warrior.")
        return Warrior(name)



def battle(player, wizard):

    while wizard.health > 0 and player.health > 0:

        print("\n--- Your Turn ---")

        print("1. Attack")

        print("2. Use Special Ability")

        print("3. Use Second Ability")

        print("4. Heal")

        print("5. View Stats")



        choice = input("Choose an action: ")



        if choice == '1':
            player.attack(wizard)
        elif choice == '2':
            if hasattr(player, 'special_ability'):
                player.special_ability(wizard)
            else:
                print(f"{player.name} doesn't have a special ability!")
        elif choice == '3':
            if isinstance(player, Warrior):
                player.berserker_rage(wizard)
            elif isinstance(player, Mage):
                player.ice_storm(wizard)
            elif isinstance(player, Archer):
                player.multishot(wizard)
            elif isinstance(player, Paladin):
                player.holy_shield()
            elif isinstance(player, Rogue):
                player.vanish()
            elif isinstance(player, Necromancer):
                player.soul_leech()
            elif isinstance(player, Monk):
                player.finisher(wizard)
            else:
                print(f"{player.name} doesn't have a second ability!")
        elif choice == '4':
            if hasattr(player, 'heal'):
                player.heal()
            else:
                print(f"{player.name} cannot heal!")
        elif choice == '5':
            player.display_stats()
        else:
            print("Invalid choice. Try again.")



        if wizard.health > 0:

            wizard.regenerate()

            wizard.attack(player)



        if player.health <= 0:

            print(f"{player.name} has been defeated!")

            break



    if wizard.health <= 0:

        print(f"The wizard {wizard.name} has been defeated by {player.name}!")



def main():

    player = create_character()

    wizard = EvilWizard("The Dark Wizard")

    battle(player, wizard)



if __name__ == "__main__":

    main()

