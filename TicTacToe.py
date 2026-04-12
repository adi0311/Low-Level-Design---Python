"""
    Functional Requirements:
    1. User should be able to initialize a new game with a 3 * 3 board.
    2. 2 players play at one time with alternating turns.
    3. Player placing their 3 sign diagonally, vertically or horizontally wins.
    4. Every move should be valid(no player should place their token on other player's token).
    5. Game ends in a tie if all the cells are filled without winning condition.

    Entities:
    1. Game
    2. Board
    4. Player

    Relationship:
    Evey game has a board and 2 players
    Every board has 2 players with their signs
"""

class Player:
    def __init__(self, number: int, sign: str):
        self.number = number
        self.sign = sign

class InvalidMoveException(Exception):
    pass

class Board:
    def __init__(self):
        self.board = [[''] * 3 for _ in range(3)]
    
    def valid_bounds(self, i: int, j: int) -> bool:
        return 0 <= i < 3 and 0 <= j < 3
    
    def make_move(self, row: int, col: int, sign: str):
        if not self.valid_bounds(row, col):
            raise InvalidMoveException("Invalid Move: Cell doesn't exist in grid")
        if self.board[row][col] != '':
            raise InvalidMoveException('Invalid Move: Other player sign is already there.')
        self.board[row][col] = sign

    def valid_diagonal(self, sign: str) -> bool:
        for i in range(3):
            if self.board[i][i] != sign:
                return False
        return True
    
    def valid_anti_diagonal(self, sign: str):
        for i in range(3):
            if self.board[2 - i][i] != sign:
                return False
        return True
    
    def valid_row(self, sign: str):
        for i in range(3):
            valid = True
            for j in range(3):
                if self.board[i][j] != sign:
                    valid = False
                    break
            if valid:
                return True
        return False
    
    def valid_col(self, sign: str):
        for i in range(3):
            valid = True
            for j in range(3):
                if self.board[j][i] != sign:
                    valid = False
                    break
            if valid:
                return True
        return False
    
    def check_win(self, sign: str) -> bool:
        return self.valid_diagonal(sign) or self.valid_anti_diagonal(sign) or self.valid_row(sign) or self.valid_col(sign)
    
    def check_tie(self) -> bool:
        for i in range(3):
            for j in range(3):
                if self.board[i][j] == '':
                    return False
        return True

class Game:
    def __init__(self):
        self.player1 = Player(1, "X")
        self.player2 = Player(2, "O")
        self.board = Board()
        self.turn = 1
        self.finished = False
        self.winner = -1

    def make_move(self, row: int, col: int):
        if self.finished:
            if self.winner == -1:
                raise Exception("Game finished: With a tie.")
            raise Exception(f"Game finished: With Player {self.winner} as the winner")
        current_player = self.player1 if self.turn == self.player1.number else self.player2
        self.board.make_move(row, col, current_player.sign)
        if self.board.check_win(current_player.sign):
            print("Player", current_player.number, "has won the game.")
            self.finished = True
            self.winner = current_player.number
            return
        if self.board.check_tie():
            self.finished = True
            print("There is a tie")
            return
        self.turn = 3 - self.turn # If turn = 1, it will become 2 and if it's 2, it will become 1 -> alternating b/w 2 players


game = Game()
game.make_move(0, 0)
game.make_move(0, 1)
game.make_move(0, 1)
game.make_move(1, 1)
game.make_move(0, 2)
game.make_move(2, 1)
game.make_move(1, 0)
game.make_move(2, 0)
game.make_move(2, 2)
game.make_move(1, 2)
print(game.board.board)
