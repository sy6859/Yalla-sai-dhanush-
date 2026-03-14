class Board:
    def __init__(self):
        self.board = self.initialize_board()

    def initialize_board(self):
        return [[None] * 8 for _ in range(8)]

    def display(self):
        for row in self.board:
            print(' '.join(piece if piece else '.' for piece in row))


class ChessGame:
    def __init__(self):
        self.board = Board()

    def start(self):
        self.board.display()

if __name__ == '__main__':
    game = ChessGame()
    game.start()