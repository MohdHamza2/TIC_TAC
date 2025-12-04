# -----------------------------------------------------------
# TIC-TAC-TOE AI USING MINIMAX (INTERNSHIP TASK)
# Developed by: Mohammed Hamza
# -----------------------------------------------------------

import math

# Display the board
def print_board(board):
    print("\n")
    for row in board:
        print(" | ".join(row))
        print("-" * 9)

# Check for winner
def check_winner(board):
    # Rows & Columns
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] != " ":
            return board[i][0]
        if board[0][i] == board[1][i] == board[2][i] != " ":
            return board[0][i]

    # Diagonals
    if board[0][0] == board[1][1] == board[2][2] != " ":
        return board[0][0]

    if board[0][2] == board[1][1] == board[2][0] != " ":
        return board[0][2]

    return None

# Check if board is full
def is_board_full(board):
    for row in board:
        if " " in row:
            return False
    return True

# Minimax algorithm
def minimax(board, depth, is_maximizing):
    winner = check_winner(board)

    # Score assignment
    if winner == "O":  # AI wins
        return 1
    elif winner == "X":  # Human wins
        return -1
    elif is_board_full(board):  # Draw
        return 0

    if is_maximizing:  # AI turn
        best_score = -math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == " ":
                    board[i][j] = "O"
                    score = minimax(board, depth + 1, False)
                    board[i][j] = " "
                    best_score = max(score, best_score)
        return best_score

    else:  # Human turn
        best_score = math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == " ":
                    board[i][j] = "X"
                    score = minimax(board, depth + 1, True)
                    board[i][j] = " "
                    best_score = min(score, best_score)
        return best_score


# AI chooses best move
def best_move(board):
    best_score = -math.inf
    move = None

    for i in range(3):
        for j in range(3):
            if board[i][j] == " ":
                board[i][j] = "O"
                score = minimax(board, 0, False)
                board[i][j] = " "
                if score > best_score:
                    best_score = score
                    move = (i, j)

    return move


# -----------------------------
# MAIN GAME LOOP
# -----------------------------
board = [[" ", " ", " "] for _ in range(3)]

print("\nTIC-TAC-TOE (You = X, AI = O)")
print_board(board)

while True:
    # Human turn
    row = int(input("\nEnter row (0,1,2): "))
    col = int(input("Enter column (0,1,2): "))

    if board[row][col] != " ":
        print("Cell already taken. Try again.")
        continue

    board[row][col] = "X"
    print_board(board)

    # Check if human wins
    if check_winner(board) == "X":
        print("You win! 😲 (This should never happen)")
        break

    if is_board_full(board):
        print("It's a draw!")
        break

    # AI Move
    print("\nAI is thinking...\n")
    ai_row, ai_col = best_move(board)
    board[ai_row][ai_col] = "O"
    print_board(board)

    # Check if AI wins
    if check_winner(board) == "O":
        print("AI wins! 🤖🏆")
        break

    if is_board_full(board):
        print("It's a draw!")
        break
