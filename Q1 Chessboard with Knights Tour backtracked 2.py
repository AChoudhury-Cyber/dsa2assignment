import matplotlib.pyplot as plt
import numpy as np
import random

N = 8
board = [[-1]*N for _ in range(N)]

moves_x = [2, 1, -1, -2, -2, -1, 1, 2]
moves_y = [1, 2, 2, 1, -1, -2, -2, -1]

def is_valid(x, y):
    return 0 <= x < N and 0 <= y < N and board[x][y] == -1

def count_onward(x, y):
    c = 0
    for i in range(8):
        nx, ny = x + moves_x[i], y + moves_y[i]
        if is_valid(nx, ny):
            c += 1
    return c

def get_sorted_moves(x, y):
    moves = []
    for i in range(8):
        nx, ny = x + moves_x[i], y + moves_y[i]
        if is_valid(nx, ny):
            moves.append((count_onward(nx, ny), nx, ny))
    random.shuffle(moves)      
    return sorted(moves)    

def solve(step, x, y, sx, sy):
    if step == N*N:

        for i in range(8):
            if x + moves_x[i] == sx and y + moves_y[i] == sy:
                return True
        return False

    moves = get_sorted_moves(x, y)
    for _, nx, ny in moves:
        board[nx][ny] = step
        if solve(step+1, nx, ny, sx, sy):
            return True
        board[nx][ny] = -1   

    return False

def draw_solution():
    chess = (np.add.outer(np.arange(N), np.arange(N)) % 2)
    plt.figure(figsize=(6,6))
    plt.imshow(chess, cmap='binary', origin='lower')
    for i in range(N):
        for j in range(N):
            plt.text(j, i, str(board[i][j]), ha='center', va='center', color='red')
    plt.title("Closed Knight’s Tour")
    plt.show()

print("Searching for a closed Knight’s Tour...\n")

found = False
for sx in range(N):
    for sy in range(N):
        board = [[-1]*N for _ in range(N)]
        board[sx][sy] = 0
        print(f"Trying start square ({sx},{sy})...")
        if solve(1, sx, sy, sx, sy):
            print("Closed Knight’s Tour found!")
            for row in board:
                print(row)
            draw_solution()
            found = True
            break
    if found:
        break

if not found:
    print("No closed tour exists (very unlikely). Run again.")
