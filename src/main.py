import os
import time
from sudoku_board import generate_puzzle, print_board

SLEEP_TIME = 0.0001

def is_safe(board, row, col, num):
    # Row and Column check
    for i in range(9):
        if board[row][i] == num or board[i][col] == num:
            return False

    # 3x3 Box check
    br, bc = 3 * (row // 3), 3 * (col // 3)
    for i in range(br, br + 3):
        for j in range(bc, bc + 3):
            if board[i][j] == num:
                return False
    return True

def solve(board, stats, visualize=True):
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                for num in range(1, 10):
                    # Increment the iteration counter
                    stats['iterations'] += 1

                    if is_safe(board, row, col, num):
                        board[row][col] = num

                        if visualize:
                            clear_screen()
                            print_board(board)
                            # Display live iteration count
                            print(f"\nIterations: {stats['iterations']}")
                            time.sleep(0.01)

                        if solve(board, stats, visualize):
                            return True

                        board[row][col] = 0 # Backtrack
                return False
    return True

def clear_screen():
    # \033[H moves the cursor to the top left
    # \033[J clears the screen from the cursor down
    print("\033[H\033[J", end="")

if __name__ == "__main__":
    # Initialization
    puzzle = generate_puzzle(difficulty=60)
    clear_screen()
    print("Initial Puzzle:")
    print_board(puzzle)
    input("\nPress Enter to watch the solving process...")

    # Run
    clear_screen()

    # Initialize stats dictionary to pass by reference
    stats = {'iterations': 0}

    if solve(puzzle, stats, visualize=True):
        # Final clear to show the clean board
        os.system('cls' if os.name == 'nt' else 'clear')
        print("Final Solution:")
        print_board(puzzle)
        print(f"\nSuccess! Puzzle Solved in {stats['iterations']} iterations.")
    else:
        print("\nThis puzzle is unsolvable.")
