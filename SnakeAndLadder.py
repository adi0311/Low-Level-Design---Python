"""
    Functional Requirements:
    1. There will be a game.
    2. Multiple players can play a game.
    3. There will be random ladders and snakes.
    4. The player that reaches last number on the game wins.

    Entities:
    1. Player
    2. Dice
    3. Board
    4. Game
    5. Snake
    6. Ladder
"""

from random import randrange

class Player:
    def __init__(self, id: int):
        self.id = id
        self.current_position = 0
    
    def get_current_position(self):
        return self.current_position
    
    def update_current_position(self, position):
        self.current_position = position

class Dice:
    def __init__(self, sides: int=6):
        self.sides = sides
    
    def draw_number(self):
        return randrange(1, self.sides + 1)


class FastMovers:
    def __init__(self, start: int, end: int):
        self.start = start
        self.end = end
    
    def get_the_end(self):
        return self.end

class Snake(FastMovers):
    def __init__(self, start: int, end: int):
        super().__init__(start, end)

class Ladder(FastMovers):
    def __init__(self, start: int, end: int):
        super().__init__(start, end)

class Board:
    def __init__(self, snakes: list[Snake], ladders: list[Ladder], size: int=100):
        self.size = size
        self.snakes = snakes
        self.ladders = ladders
    
    # One of the optimizations here is to add the starting and ending
    # position of all the snakes and ladders in a map for O(1) lookup
    # instead of O(N) loop.
    def check_for_snake_or_ladder(self, position) -> int:
        # first check for snake
        for snake in self.snakes:
            if snake.start == position:
                return snake.get_the_end()
        # then check for ladder. Order doesn't matter
        for ladder in self.ladders:
            if ladder.start == position:
                return ladder.get_the_end()
        return -1
    
    def move_player(self, current_position: int, number: int) -> int:
        new_position = current_position + number
        if new_position > self.size:
            return current_position
        snake_or_ladder_jump = self.check_for_snake_or_ladder(new_position)
        if snake_or_ladder_jump != -1:
            new_position = snake_or_ladder_jump
        return new_position
    
    def check_win(self, current_position: int) -> bool:
        return current_position == self.size

class Game:
    def __init__(self, board: Board, players: list[Player], dice: Dice):
        self.board = board
        self.players = players
        self.index = 0
        self.total_players = len(players)
        self.dice = dice
        self.winner: Player = None
    
    def make_move(self):
        drawn_number = self.dice.draw_number()
        current_player = self.players[self.index]
        new_position = self.board.move_player(current_player.get_current_position(), drawn_number)
        current_player.update_current_position(new_position)
        if self.board.check_win(current_player.get_current_position()):
            self.winner = current_player
            return
        self.index = (self.index + 1) % self.total_players

game = Game(
    Board(
        [Snake(99, 15), Snake(55, 32), Snake(85, 52), Snake(48, 30)],
        [Ladder(12, 90), Ladder(35, 76), Ladder(58, 84), Ladder(65, 88)]
    ),
    [
        Player(1),
        Player(2),
        Player(3),
        Player(4),
        Player(5),
        Player(6)
    ],
    Dice(8)
)

while game.winner is None:
    game.make_move()
print("Winner of the game is", game.winner.id)
