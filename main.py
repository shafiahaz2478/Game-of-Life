import random
import time
import numpy as np
import copy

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



def next_board(board):
    new_board = copy.deepcopy(board)
    rows = len(board)
    cols = len(board[0])

    for i in range(rows):
        for j in range(cols):
            live_neighbors = 0
            for k in range(-1, 2):
                for l in range(-1, 2):
                    if k == 0 and l == 0:
                        continue

                    ni, nj = i + k, j + l
                    if 0 <= ni < rows and 0 <= nj < cols:
                        if board[ni][nj] == 1:
                            live_neighbors += 1

            current_cell = board[i][j]

            if current_cell == 1:
                if live_neighbors < 2 or live_neighbors > 3:
                    new_board[i][j] = 0
                else:
                    new_board[i][j] = 1
            else:
                if live_neighbors == 3:
                    new_board[i][j] = 1
    return new_board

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

def put_in_another_one(small_board, R , C):
    board = np.zeros((R,C))
    r = len(small_board)
    c = len(small_board[0])
    y_start = (R - r) // 2
    x_start = (C - c) // 2

    y_end = y_start + r
    x_end = x_start + c

    board[y_start:y_end, x_start:x_end] = small_board

    return board
glider_gun =\
[[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0],
 [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,1,0,0,0,0,0,0,0,0,0,0,0],
 [0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,0,0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,1,1],
 [0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,1,0,0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,1,1],
 [1,1,0,0,0,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
 [1,1,0,0,0,0,0,0,0,0,1,0,0,0,1,0,1,1,0,0,0,0,1,0,1,0,0,0,0,0,0,0,0,0,0,0],
 [0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0],
 [0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
 [0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]]

life_board = load_board_state('toad.txt')
life_board = put_in_another_one(glider_gun, 51, 90)

render(life_board)

for i in range(1000):
    life_board = next_board(life_board)
    render(life_board)