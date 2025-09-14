import sys
from game import Game

def main():
    print("Welcome to PyAdventure: A Text-Based RPG")
    game = Game()
    game.start()

if __name__ == "__main__":
    main()