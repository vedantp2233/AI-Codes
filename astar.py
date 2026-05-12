# 8 Puzzle using Heuristic Function

# Print board
def print_board(board):
    for i in range(0, 9, 3):
        print(board[i:i+3])
    print()


# Heuristic function
# Counts misplaced tiles
def heuristic(board, goal):

    count = 0

    for i in range(9):
        if board[i] != goal[i] and board[i] != -1:
            count += 1

    return count


# Generate possible moves
def get_moves(empty):

    moves = []

    # UP
    if empty not in [0, 1, 2]:
        moves.append(empty - 3)

    # DOWN
    if empty not in [6, 7, 8]:
        moves.append(empty + 3)

    # LEFT
    if empty not in [0, 3, 6]:
        moves.append(empty - 1)

    # RIGHT
    if empty not in [2, 5, 8]:
        moves.append(empty + 1)

    return moves


# Solve function
def solve(board, goal):

    visited = []

    while board != goal:

        visited.append(board[:])

        empty = board.index(-1)

        possible_moves = get_moves(empty)

        best_board = None
        best_h = 999

        # Try all moves
        for move in possible_moves:

            new_board = board[:]

            # Swap
            new_board[empty], new_board[move] = \
                new_board[move], new_board[empty]

            # Heuristic value
            h = heuristic(new_board, goal)

            # Choose best move
            if h < best_h and new_board not in visited:
                best_h = h
                best_board = new_board

        # If stuck
        if best_board is None:
            print("No solution found!")
            return

        board = best_board

    print("Goal State Reached!")
    print_board(board)


# Input start state
board = []

print("Enter start state (-1 for empty):")

for i in range(9):
    board.append(int(input()))

# Input goal state
goal = []

print("Enter goal state:")

for i in range(9):
    goal.append(int(input()))

# Solve puzzle
solve(board, goal)