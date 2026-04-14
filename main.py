import random

def rand_state(height, width):
    board = []
    for i in range(height):
        board.append([])
        for j in range(width):
            rand = random.random()
            if rand < 0.85:
                board[i].append(0)
            else:
                board[i].append(1)


    return board

def render(board):
    for row in board:
        print("|", end="")
        for col in row:
            if col == 0:
                print(" ", end="\t")
            else:
                print("#", end="\t")
        print("|\n", end="")

board = rand_state(10, 10)


render(board)