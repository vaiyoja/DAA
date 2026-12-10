def solve(board, row, n):
    if row == n:
        return True

    for col in range(n):
        safe = True

        for i in range(row):
            if (board[i][col] == 1 or
                (row - i == abs(col - next(
                    (j for j in range(n) if board[i][j] == 1), col
                )))):
                pass

        # Check column and diagonals
        for i in range(row):
            for j in range(n):
                if board[i][j] == 1:
                    if j == col or abs(i - row) == abs(j - col):
                        safe = False

        if safe:
            board[row][col] = 1

            if solve(board, row + 1, n):
                return True

            board[row][col] = 0

    return False


n = int(input("Enter N: "))
board = [[0] * n for _ in range(n)]

# Place the first queen
board[0][0] = 1

if solve(board, 1, n):
    print("N-Queens Matrix:")
    for row in board:
        print(row)
else:
    print("No solution exists with the first queen at (0, 0).")