import random

# Initialize the game board
game_board = [" " for _ in range(9)]

# Display the board
def show_board():
    print("\n")
    for i in range(3):
        print(" " + " | ".join(game_board[i*3:(i+1)*3]))
        if i < 2:
            print("---+---+---")
    print("\n")

# Check if a player has won
def has_won(symbol):
    win_patterns = [
        [0,1,2], [3,4,5], [6,7,8],  # Rows
        [0,3,6], [1,4,7], [2,5,8],  # Columns
        [0,4,8], [2,4,6]            # Diagonals
    ]
    return any(all(game_board[pos] == symbol for pos in pattern) for pattern in win_patterns)

# Check for draw
def is_full():
    return " " not in game_board

# AI uses Minimax algorithm
def minimax(is_ai_turn):
    if has_won("O"):
        return 1
    elif has_won("X"):
        return -1
    elif is_full():
        return 0

    if is_ai_turn:
        best_score = -999
        for i in range(9):
            if game_board[i] == " ":
                game_board[i] = "O"
                score = minimax(False)
                game_board[i] = " "
                best_score = max(best_score, score)
        return best_score
    else:
        best_score = 999
        for i in range(9):
            if game_board[i] == " ":
                game_board[i] = "X"
                score = minimax(True)
                game_board[i] = " "
                best_score = min(best_score, score)
        return best_score

# AI chooses the best move
def ai_choice():
    best_score = -999
    chosen_spot = None
    for i in range(9):
        if game_board[i] == " ":
            game_board[i] = "O"
            score = minimax(False)
            game_board[i] = " "
            if score > best_score:
                best_score = score
                chosen_spot = i
    return chosen_spot

# Main game function
def start_game():
    print("=== Tic Tac Toe Game ===")
    print("You are X, AI is O")
    show_board()

    while True:
        # Player's move
        try:
            pos = int(input("Enter your position (1-9): ")) - 1
            if pos < 0 or pos > 8 or game_board[pos] != " ":
                print("Invalid move! Try again.")
                continue
            game_board[pos] = "X"
        except ValueError:
            print("Enter a valid number between 1 and 9!")
            continue

        show_board()

        if has_won("X"):
            print(" Congratulations! You defeated the AI!")
            break

        if is_full():
            print("It's a draw!")
            break

        # AI's move
        print("AI is thinking...")
        ai_pos = ai_choice()
        game_board[ai_pos] = "O"
        show_board()

        if has_won("O"):
            print(" AI wins! Better luck next time.")
            break

        if is_full():
            print(" It's a draw!")
            break

# Start the game
if __name__ == "__main__":
    start_game()
