class BuggyInventory:
    items = []

    def __init__(self, owner):
        self.owner = owner

    def add_item(self, item):
        self.items.append(item)

print("--- Demonstrating the Mutable Class Attribute Bug ---")
player1 = BuggyInventory("Player 1")
player2 = BuggyInventory("Player 2")

player1.add_item("Sword")
print(f"{player1.owner}'s items: {player1.items}")
print(f"{player2.owner}'s items: {player2.items}")


class FixedInventory:
    def __init__(self, owner):
        self.owner = owner
        self.items = []

    def add_item(self, item):
        self.items.append(item)

print("\n--- Demonstrating the Corrected Version ---")
player3 = FixedInventory("Player 3")
player4 = FixedInventory("Player 4")

player3.add_item("Shield")
print(f"{player3.owner}'s items: {player3.items}")
print(f"{player4.owner}'s items: {player4.items}")