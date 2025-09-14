class Map:
    def __init__(self, size=5):
        self.size = size
        self.player_position = [self.size // 2, self.size // 2]

    def display(self):
        for y in range(self.size):
            for x in range(self.size):
                if [x, y] == self.player_position:
                    print("P ", end="")
                else:
                    print(". ", end="")
            print()

    def move_player(self, direction):
        x, y = self.player_position
        if direction == 'north' and y > 0:
            self.player_position[1] -= 1
            return True
        elif direction == 'south' and y < self.size - 1:
            self.player_position[1] += 1
            return True
        elif direction == 'east' and x < self.size - 1:
            self.player_position[0] += 1
            return True
        elif direction == 'west' and x > 0:
            self.player_position[0] -= 1
            return True
        return False