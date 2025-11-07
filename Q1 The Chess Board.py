import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle

def draw_board(n=8, start=None):
    """
    Draws an empty n x n chessboard.
    Optionally highlight a starting square like ('b', 1) or (1, 2) (file, rank).
    Files are 'a'.. and ranks are 1..n.
    """
    board = (np.add.outer(np.arange(n), np.arange(n)) % 2)

    plt.figure(figsize=(6, 6))
    plt.imshow(board, cmap='binary', origin='lower', interpolation='nearest')

    files = [chr(ord('a') + i) for i in range(n)]
    ranks = [str(i+1) for i in range(n)]
    plt.xticks(range(n), files)
    plt.yticks(range(n), ranks)

    plt.gca().set_xticks(np.arange(-.5, n, 1), minor=True)
    plt.gca().set_yticks(np.arange(-.5, n, 1), minor=True)
    plt.grid(which='minor', color='gray', linewidth=0.8)
    plt.tick_params(length=0)

    if start is not None:
        if isinstance(start[0], str):
            x = ord(start[0].lower()) - ord('a')
            y = start[1] - 1
        else:                          
            x, y = start
        rect = Rectangle((x-0.5, y-0.5), 1, 1, linewidth=2, edgecolor='red', facecolor='none')
        plt.gca().add_patch(rect)

    plt.title("Empty Chessboard")
    plt.tight_layout()
    plt.show()


draw_board(n=8)              
draw_board(n=8, start=('b', 1))  
