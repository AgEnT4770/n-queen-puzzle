N = 9

# Create empty board
board = [[0]*N for _ in range(N)]

# This array holds which row we placed a queen in each column
row_for_col = [-1] * N

col = 0   # start from first column

while col >= 0:

    # Move to next row in this column
    row_for_col[col] += 1

    # Tried all rows → backtrack
    if row_for_col[col] == N:
        row_for_col[col] = -1
        col -= 1
        continue

    r = row_for_col[col]

    # ---- SAFETY CHECK (imperative) ----
    safe = True

    # Check same row in previous columns
    for c in range(col):
        if row_for_col[c] == r:   # same row
            safe = False
            break

    # Check diagonals
    if safe:
        for c in range(col):
            rr = row_for_col[c]
            if abs(rr - r) == abs(c - col):
                safe = False
                break

    # If safe → place queen and go to next column
    if safe:
        col += 1

        # If solution found → break
        if col == N:
            break

# Build board from row_for_col
for c in range(N):
    board[row_for_col[c]][c] = 1

# Print solution
for i in range(N):
    for j in range(N):
        print(board[i][j], end=" ")
    print()
