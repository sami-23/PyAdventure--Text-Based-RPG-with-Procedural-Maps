import random
from map import Map
from player import Player

class Game:
    def __init__(self):
        self.player = Player()
        self.map = Map()

    def start(self):
        print("Starting a new adventure...")
        self.player.create_character()
        self.play()

    def play(self):
        while True:
            self.map.display()
            choice = input("What would you like to do? (move, status, quit): ").strip().lower()
            if choice == 'move':
                self.move()
            elif choice == 'status':
                self.player.display_status()
            elif choice == 'quit':
                print("Thanks for playing!")
                sys.exit()
            else:
                print("Invalid option. Try again.")

    def move(self):
        direction = input("Which direction? (north, south, east, west): ").strip().lower()
        if direction in ['north', 'south', 'east', 'west']:
            moved = self.map.move_player(direction)
            if moved:
                event = random.choice(['nothing', 'enemy', 'treasure'])
                if event == 'enemy':
                    self.encounter_enemy()
                elif event == 'treasure':
                    self.find_treasure()
            else:
                print("You can't move in that direction.")
        else:
            print("Invalid direction.")

    def encounter_enemy(self):
        print("An enemy approaches!")
        # Implement combat mechanics here

    def find_treasure(self):
        print("You found a treasure!")
        # Implement treasure finding mechanics here