import random
import os
import time

def rand_state(height, width):
    board = []
    for i in range(height):
        board.append([])
        for j in range(width):
            rand = random.random()
            if rand < 0.9:
                board[i].append(0)
            else:
                board[i].append(1)


    return board

def render(board):
    print("\033c", end="")
    time.sleep(0.1)
    for row in board:
        print("|", end=" ")
        for col in row:
            if col == 0:
                print(" ", end=" ")
            else:
                print("#", end=" ")
        print("\b|\n", end="")

def is_alive(board, i , j):

    if 0 <= i < len(board):
        if 0 <= j < len(board[i]):
            if board[i][j] == 1:
                return True
    return False


def next_board(board):
    next_board = board[:]
    for i in range(len(board)):
        for j in range(len(board[i])):
            num = board[i][j]
            live_neighbors = 0
            for k in range(3):
                for l in range(3):
                    if k == 1 and l == 1:
                        continue
                    if is_alive(next_board, i + k - 1, j + l - 1):
                        live_neighbors += 1

            if num == 0:
                if live_neighbors == 3:
                    next_board[i][j] = 1
                continue

            if live_neighbors == 0 or live_neighbors == 1:
                next_board[i][j] = 0

            if live_neighbors == 2 or live_neighbors == 3:
                next_board[i][j] = 1

            if live_neighbors > 3:
                next_board[i][j] = 0

    return next_board

def load_board_state(filename):
    board = []
    with open(filename, 'r') as f:
        i = -1
        for line in f:
            i += 1
            board.append([])
            line = line.strip()
            for char in line:
                char = int(char)

                board[i].append(char)
    return board



life_board = load_board_state('toad.txt')

render(life_board)
for i in range(1000):
    life_board = next_board(life_board)
    render(life_board)