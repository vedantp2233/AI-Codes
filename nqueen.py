n = int(input("Enter value of N: "))
board = [[0] * n for _ in range(n)]

def isSafe(row, col):
    
    for i in range(row):
        if board[i][col] == 1:
            return False
    # Check left diagonal
    i = row - 1
    j = col - 1

    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    # Check right diagonal
    i = row - 1
    j = col + 1

    while i >= 0 and j < n:
        if board[i][j] == 1:
            return False
        i -= 1
        j += 1
    return True

# Solve using backtracking
def solve(row):
    # All queens placed
    if row == n:
        print("\nSolution:")

        for i in board:
            print(i)
        return True

    for col in range(n):
        if isSafe(row, col):
            board[row][col] = 1
            if solve(row + 1):
                return True
            # Backtracking
            board[row][col] = 0
    return False


if not solve(0):
    print("No Solution Found")