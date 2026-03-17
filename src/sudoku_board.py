import random

SEED_BOARD = [
    [4, 3, 5, 2, 6, 9, 7, 8, 1],
    [6, 8, 2, 5, 7, 1, 4, 9, 3],
    [1, 9, 7, 8, 3, 4, 5, 6, 2],
    [8, 2, 6, 1, 9, 5, 3, 4, 7],
    [3, 7, 4, 6, 8, 2, 9, 1, 5],
    [9, 5, 1, 7, 4, 3, 6, 2, 8],
    [5, 1, 9, 3, 2, 6, 8, 7, 4],
    [2, 4, 8, 9, 5, 7, 1, 3, 6],
    [7, 6, 3, 4, 1, 8, 2, 5, 9]
]

def print_board(board):
    for i in range(9):
        if i % 3 == 0 and i != 0:
            print("- - - - - - - - - - - -")
        for j in range(9):
            if j % 3 == 0 and j != 0:
                print(" | ", end="")
            val = board[i][j]
            print(f"{val if val != 0 else '.'} ", end="")
            if j == 8:
                print()

def shuffle_board(board):
    """Applies valid Sudoku transformations."""
    # Symbol Swap
    nums = list(range(1, 10))
    random.shuffle(nums)
    mapping = {i + 1: nums[i] for i in range(9)}
    board = [[mapping[cell] for cell in row] for row in board]

    # Row/Col Shuffles (local to 3x3 bands)
    def shuffle_bands(grid):
        new_grid = []
        for i in range(0, 9, 3):
            band = grid[i:i+3]
            random.shuffle(band)
            new_grid.extend(band)
        return new_grid

    board = shuffle_bands(board) # Shuffle rows
    board = [list(r) for r in zip(*board)] # Transpose
    board = shuffle_bands(board) # Shuffle columns
    return [list(r) for r in zip(*board)] # Transpose back

def generate_puzzle(difficulty=40):
    """Returns a shuffled board with 'difficulty' number of holes."""
    full_board = shuffle_board([row[:] for row in SEED_BOARD])
    puzzle = [row[:] for row in full_board]

    cells = [(r, c) for r in range(9) for c in range(9)]
    random.shuffle(cells)

    for i in range(min(difficulty, 81)):
        r, c = cells[i]
        puzzle[r][c] = 0
    return puzzle
