import random


class Player:
    def __init__(self, name, health, attack_range):
        self.player = name
        self.health = health
        self.attack_range = attack_range

    def is_alive(self):
        return self.health > 0

    def attack(self):
        return random.randint(*self.attack_range)

    def take_damage(self, amount):
        self.health = max(0, self.health - amount)


def show_status(hero, enemy):
    print(f"\n{hero.player}: {hero.health} HP   |   {enemy.player}: {enemy.health} HP")


def battle():
    hero = Player("Alex", 100, (10, 20))
    enemy = Player("Goblin", 80, (8, 18))

    print("A wild Goblin appears! Type 'attack' to fight or 'run' to flee.")

    while hero.is_alive() and enemy.is_alive():
        show_status(hero, enemy)
        action = input("Your move: ").strip().lower()

        if action == "run":
            print(f"{hero.player} fled the battle. Game over.")
            return

        if action != "attack":
            print("Not a valid move. Try 'attack' or 'run'.")
            continue

        # Hero attacks
        dmg = hero.attack()
        enemy.take_damage(dmg)
        print(f"{hero.player} hits {enemy.player} for {dmg} damage!")

        if not enemy.is_alive():
            print(f"\n{enemy.player} has been defeated! {hero.player} wins!")
            return

        # Enemy attacks back
        dmg = enemy.attack()
        hero.take_damage(dmg)
        print(f"{enemy.player} hits {hero.player} for {dmg} damage!")

        if not hero.is_alive():
            print(f"\n{hero.player} has been defeated! {enemy.player} wins!")
            return


if __name__ == "__main__":
    battle()
