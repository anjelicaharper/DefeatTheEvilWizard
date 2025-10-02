import random

# Base Character class
class Character:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.max_health = health  

    def attack(self, opponent):
        damage = random.randint(int(self.attack_power * 0.8), int(self.attack_power * 1.2))
        opponent.health -= damage
        print(f"{self.name} attacks {opponent.name} for {damage} damage!")
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")

    def heal(self, amount):
        self.health = min(self.max_health, self.health + amount)
        print(f"{self.name} heals for {amount}. Current health: {self.health}/{self.max_health}")

    def display_stats(self):
        print(f"{self.name}'s Stats - Health: {self.health}/{self.max_health}, Attack Power: {self.attack_power}")

# Warrior class
class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, health=140, attack_power=25)

    def special_ability_1(self, opponent):
        print(f"{self.name} uses Power Strike!")
        damage = self.attack_power + 15
        opponent.health -= damage
        print(f"{opponent.name} takes {damage} damage!")

    def special_ability_2(self, opponent):
        print(f"{self.name} uses Fortify! Gains temporary shield and heals a bit.")
        self.shield = True
        self.heal(15)

# Valkyrie class
class Valkyrie(Character):
    def __init__(self, name):
        super().__init__(name, health=130, attack_power=30)

    def special_ability_1(self, opponent):
        print(f"{self.name} uses Spear Thrust!")
        damage = self.attack_power + 20
        opponent.health -= damage
        print(f"{opponent.name} takes {damage} damage!")

    def special_ability_2(self, opponent):
        print(f"{self.name} uses Winged Guard! Blocks the next attack.")
        self.shield = True

# EvilWizard class
class EvilWizard(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=15)

    def regenerate(self):
        self.health += 5
        self.health = min(self.health, self.max_health)
        print(f"{self.name} regenerates 5 health! Current health: {self.health}")

# Character creation
def create_character():
    print("Choose your character class:")
    print("1. Warrior")
    print("2. Valkyrie")

    class_choice = input("Enter the number of your class choice: ")
    name = input("Enter your character's name: ")

    if class_choice == '1':
        return Warrior(name)
    elif class_choice == '2':
        return Valkyrie(name)
    else:
        print("Invalid choice. Defaulting to Warrior.")
        return Warrior(name)

# Battle system
def battle(player, wizard):
    player.shield = False  # Initialize shield status

    while wizard.health > 0 and player.health > 0:
        print("\n--- Your Turn ---")
        print("1. Attack")
        print("2. Use Special Ability")
        print("3. Heal")
        print("4. View Stats")
        choice = input("Choose an action: ")

        if choice == '1':
            player.attack(wizard)
        elif choice == '2':
            print("Choose ability:")
            print("1. Special Ability 1")
            print("2. Special Ability 2")
            ability_choice = input("Enter choice: ")
            if ability_choice == '1':
                player.special_ability_1(wizard)
            elif ability_choice == '2':
                player.special_ability_2(wizard)
            else:
                print("Invalid ability choice.")
        elif choice == '3':
            player.heal(25)
        elif choice == '4':
            player.display_stats()
        else:
            print("Invalid choice. Try again.")

        # Wizard's turn
        if wizard.health > 0:
            wizard.regenerate()
            if hasattr(player, 'shield') and player.shield:
                print(f"{player.name}'s shield blocks the attack!")
                player.shield = False
            else:
                wizard.attack(player)

        # Check for defeat
        if player.health <= 0:
            print(f"{player.name} has been defeated! Game Over.")
            break
        if wizard.health <= 0:
            print(f"{player.name} has defeated the Evil Wizard! Victory!")

# Main function
def main():
    player = create_character()
    wizard = EvilWizard("The Dark Wizard")
    battle(player, wizard)

if __name__ == "__main__":
    main()
