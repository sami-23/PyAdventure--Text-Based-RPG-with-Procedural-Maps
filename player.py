class Player:
    def __init__(self):
        self.name = ''
        self.health = 100
        self.level = 1
        self.experience = 0

    def create_character(self):
        self.name = input("Enter your character's name: ")
        print(f"Character {self.name} created.")

    def display_status(self):
        print(f"Name: {self.name}")
        print(f"Health: {self.health}")
        print(f"Level: {self.level}")
        print(f"Experience: {self.experience}")